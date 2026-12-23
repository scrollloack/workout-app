"""Builds assets/human.glb: a rigged human with one clip per exercise and the muscle zones.

Needs Blender with the MPFB add-on, and node. Run from the project folder:
  blender --background --python tools/build_model.py -- tools/check
"tools/check" is where the check pictures go. Add an exercise id to work on one exercise only:
  blender --background --python tools/build_model.py -- tools/check push-up
That builds only that clip, saves its pictures, and does not write the model.
"""
import json
import os
import subprocess
import sys
from math import atan2, cos, pi, radians, sqrt

import bmesh
import bpy
from mathutils import Matrix, Vector
from bl_ext.blender_org.mpfb.services.exportservice import ExportService
from bl_ext.blender_org.mpfb.services.humanservice import HumanService
from bl_ext.blender_org.mpfb.services.targetservice import TargetService

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'assets', 'human.glb')
ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
PREVIEW = os.path.abspath(ARGS[0]) if ARGS else None
ONLY = ARGS[1] if len(ARGS) > 1 else None
FPS = 30
SIDES = (('l', 1), ('r', -1))
FOREARM_SHARE = 0.7  # the part of a hand's turn that the forearm takes; the wrist takes the rest

# Which muscle zones each exercise shows is decided in data/exercises.js, the one home of that fact.
dump = "import('./data/exercises.js').then(m => console.log(JSON.stringify(m.EXERCISES)))"
EXERCISES = {e['id']: e for e in json.loads(
    subprocess.run(['node', '-e', dump], cwd=ROOT, capture_output=True, text=True, check=True).stdout)}

# Muscle zones, as soft blobs placed on the resting body. The colour is only for the zone check picture.
# name: (colour, bone, place along the bone 0..1, offset in metres (x = outward, y = back, z = up), half length, radius)
# A bone name without a side means the left and right bone; a bone on the midline gets a blob on each side.
MUSCLES = {
    'quads': ((1, 0, 0), 'thigh', 0.48, (0.01, -0.05, 0.0), 0.22, 0.11),
    'glutes': ((1, 0.5, 0), 'thigh', 0.0, (-0.02, 0.085, 0.03), 0.13, 0.115),
    'hams': ((1, 1, 0), 'thigh', 0.5, (0.0, 0.06, 0.0), 0.17, 0.075),
    'lowback': ((0, 0.6, 0), 'spine_01', 0.5, (0.05, 0.085, 0.0), 0.12, 0.075),
    'chest': ((0, 1, 1), 'spine_03', 1.0, (0.085, -0.11, 0.02), 0.08, 0.095),
    'abs': ((0, 0, 1), 'spine_02', 0.3, (0.04, -0.11, 0.0), 0.15, 0.07),
    'shoulders': ((0.6, 0, 1), 'upperarm', 0.08, (0.01, 0.0, 0.02), 0.09, 0.075),
    'triceps': ((1, 0, 1), 'upperarm', 0.5, (0.0, 0.035, 0.0), 0.12, 0.05),
    'biceps': ((0.5, 1, 0), 'upperarm', 0.5, (0.0, -0.035, 0.0), 0.11, 0.05),
    'forearms': ((0, 0.6, 0.6), 'lowerarm', 0.4, (0.0, 0.0, 0.0), 0.12, 0.055),
    'lats': ((1, 0.6, 0.8), 'spine_02', 1.0, (0.12, 0.06, 0.03), 0.17, 0.1),
    'hipflex': ((0.5, 0.25, 0), 'thigh', 0.0, (0.0, -0.07, 0.02), 0.09, 0.06),
}

# ---------- body and rig ----------
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
scene = bpy.context.scene
scene.render.fps = FPS

macro = TargetService.get_default_macro_info_dict()
macro.update(gender=1.0, muscle=0.85, weight=0.45)
# detailed_helpers marks the body's joints. Without them the skeleton takes the joint places of a stock body,
# and the arm bones end up centimetres outside this body's arms.
body = HumanService.create_human(detailed_helpers=True, feet_on_ground=False, macro_detail_dict=macro)
TargetService.bake_targets(body)  # first give the body its final shape, so the skeleton is fitted to that shape
rig = HumanService.add_builtin_rig(body, 'game_engine')
ExportService.bake_modifiers_remove_helpers(body, bake_masks=True, remove_helpers=True)
body.name, rig.name = 'Body', 'Rig'
assert body.matrix_local == Matrix.Identity(4), 'body must sit at the rig origin'

mesh = body.data
FLOOR = min(v.co.z for v in mesh.vertices)  # the rig's origin is at hip height, so the floor is below zero
pb, bones = rig.pose.bones, rig.data.bones
for b in pb:
    b.rotation_mode = 'QUATERNION'
body.hide_viewport = True  # skip re-skinning the mesh on every pose step
# Self-check: a bone runs through the middle of the skin it moves. It does not when the skeleton was fitted
# to another body, and then hands miss the floor, the bar and the head by centimetres.
for name in ('lowerarm_l', 'middle_03_l', 'calf_l'):
    group = body.vertex_groups[name].index
    skin = [v.co for v in mesh.vertices if any(g.group == group and g.weight > 0.5 for g in v.groups)]
    axis = (bones[name].tail_local - bones[name].head_local).normalized()
    off = sum(skin, Vector()) / len(skin) - bones[name].head_local
    off -= off.dot(axis) * axis
    assert off.length < 0.025, '%s lies %.3f m from the middle of its skin' % (name, off.length)


# ---------- posing tools (all in the rig's own space: -y is forward, z is up) ----------
def reset():
    for b in pb:
        b.location, b.rotation_quaternion, b.scale = (0, 0, 0), (1, 0, 0, 0), (1, 1, 1)


def place(name):  # where a bone's joint is now
    bpy.context.view_layer.update()
    return pb[name].matrix.to_translation()


def carried(name, point):  # where a point that rides on a bone is now, given its resting position
    bpy.context.view_layer.update()
    return pb[name].matrix @ bones[name].matrix_local.inverted() @ Vector(point)


def carried_way(name, direction):  # the same for a direction
    bpy.context.view_layer.update()
    return (pb[name].matrix @ bones[name].matrix_local.inverted()).to_3x3() @ Vector(direction)


def move(name, delta):
    bpy.context.view_layer.update()
    pb[name].matrix = Matrix.Translation(Vector(delta)) @ pb[name].matrix


def turn(name, rotation, about=None):  # rotate a bone around its own joint, or around another point
    b = pb[name]
    joint = Matrix.Translation(b.matrix.to_translation() if about is None else about)
    b.matrix = joint @ rotation @ joint.inverted() @ b.matrix


def lean(name, degrees):  # + bends the body forward, - bends it back, whichever way the body lies
    # The Root bone lies on the floor, but the whole body turns around its hips, where the rig's origin is.
    about = carried('Root', (0, 0, 0)) if name == 'Root' else None
    bpy.context.view_layer.update()
    turn(name, Matrix.Rotation(radians(degrees), 4, 'X'), about)


def aim(name, direction):  # point a bone along a direction
    bpy.context.view_layer.update()
    now = pb[name].matrix.to_quaternion() @ Vector((0, 1, 0))
    turn(name, now.rotation_difference(Vector(direction).normalized()).to_matrix().to_4x4())


def rest_way(name):  # which way a bone points on the resting body
    return (bones[name].tail_local - bones[name].head_local).normalized()


def level(name):  # give a bone back its resting direction and roll, at the place it is now
    bpy.context.view_layer.update()
    m = bones[name].matrix_local.copy()
    m.translation = pb[name].matrix.to_translation()
    pb[name].matrix = m


def reach(side, upper, lower, target, pole):
    """Bend two joined bones (thigh and calf, or upper and lower arm) so the end reaches the target.
    The joint between them bends toward pole."""
    upper, lower, target = upper + '_' + side, lower + '_' + side, Vector(target)
    start = place(upper)
    a, b = bones[upper].length, bones[lower].length
    to_target = target - start
    assert abs(a - b) < to_target.length < a + b + 2e-3, '%s cannot reach its target: %.3f m away, limb is %.3f m' % (
        upper, to_target.length, a + b)
    d = min(to_target.length, a + b - 1e-4)
    u = to_target.normalized()
    along = (a * a - b * b + d * d) / (2 * d)
    pole = Vector(pole)
    pole = (pole - pole.dot(u) * u).normalized()
    joint = start + u * along + pole * sqrt(max(0.0, a * a - along * along))
    aim(upper, joint - start)
    # An arm is bent at rest, which shows the way its elbow folds. Roll the upper bone until that fold
    # lies in the plane of the bend, or the elbow bends sideways through its own skin.
    fold = rest_way(upper).cross(rest_way(lower))
    if fold.length > 0.2:
        axis, now, wanted = (joint - start).normalized(), carried_way(upper, fold), pole.cross(u)
        turn(upper, Matrix.Rotation(atan2(axis.dot(now.cross(wanted)), now.dot(wanted)), 4, axis))
    aim(lower, start + u * d - joint)


def plant(side, ankle=None, pole=None):
    """Bend one leg so its foot lies flat at `ankle` (default: where it stands at rest).
    The knee bends toward pole (default: forward and a little outward)."""
    reach(side, 'thigh', 'calf', ankle or bones['foot_' + side].head_local, pole or (0.25 if side == 'l' else -0.25, -1, 0))
    level('foot_' + side)


def arms(upper, fore):  # directions for the left arm; the right arm mirrors them
    for side, s in SIDES:
        aim('upperarm_' + side, (upper[0] * s, upper[1], upper[2]))
        aim('lowerarm_' + side, (fore[0] * s, fore[1], fore[2]))


def basis(forward, up):  # a rotation whose columns are forward, up and their cross
    f = Vector(forward).normalized()
    u = Vector(up)
    u = (u - u.dot(f) * f).normalized()
    return Matrix((f, u, f.cross(u))).transposed()


def hand_frame(side):  # which way the fingers point and which way the back of the hand faces, right now
    wrist = place('hand_' + side)
    fingers = place('middle_01_' + side) - wrist
    back = (place('index_01_' + side) - wrist).cross(place('pinky_01_' + side) - wrist) * (1 if side == 'l' else -1)
    assert fingers.length > 1e-3 and back.length > 1e-6, 'finger bones do not start at the knuckles'
    return fingers, back


def hold(side, fingers, back, curl=0, together=0.0, thumb=None):
    """Turn a hand so its fingers point along `fingers` and its back faces `back`.
    curl closes each finger joint by that many degrees: 0 is a flat hand, below 0 bends the fingers back.
    together draws the fingers side by side: 0 is spread as at rest, 1 is parallel.
    thumb gives a direction to each of its three bones, as (along the fingers, toward the palm, away from the little finger)."""
    hand, fore = 'hand_' + side, 'lowerarm_' + side
    turn(hand, (basis(fingers, back) @ basis(*hand_frame(side)).inverted()).to_4x4())
    # A real forearm turns with the hand. Give it most of the turn, or the wrist is wrung like a cloth.
    bpy.context.view_layer.update()
    wanted = pb[hand].matrix.copy()
    axis = pb[fore].matrix.to_quaternion() @ Vector((0, 1, 0))
    relaxed = pb[fore].matrix @ bones[fore].matrix_local.inverted() @ bones[hand].matrix_local  # the hand on a resting wrist
    q = (wanted.to_3x3() @ relaxed.to_3x3().inverted()).to_quaternion()
    angle = 2 * atan2(Vector((q.x, q.y, q.z)).dot(axis), q.w)  # how far the hand is turned around the forearm
    angle -= 2 * pi * round(angle / (2 * pi))
    turn(fore, Matrix.Rotation(FOREARM_SHARE * angle, 4, axis))
    bpy.context.view_layer.update()
    pb[hand].matrix = wanted

    f, b = hand_frame(side)
    f = f.normalized()
    b = (b - b.dot(f) * f).normalized()
    for finger in ('index', 'middle', 'ring', 'pinky'):
        way = pb[finger + '_01_' + side].matrix.to_quaternion() @ Vector((0, 1, 0))
        way = (way - way.dot(b) * b).normalized().lerp(f, together).normalized()  # flat in the plane of the palm
        hinge = b.cross(way)
        for i, joint in enumerate(('01', '02', '03')):
            aim('%s_%s_%s' % (finger, joint, side), Matrix.Rotation(radians(curl * (i + 1)), 3, hinge) @ way)
    if thumb:
        out = place('index_01_' + side) - place('pinky_01_' + side)
        out = (out - out.dot(f) * f - out.dot(b) * b).normalized()
        for joint, (along, palm, away) in zip(('01', '02', '03'), thumb):
            aim('thumb_%s_%s' % (joint, side), f * along - b * palm + out * away)


BESIDE = ((0.8, 0.05, 0.6), (0.9, 0.05, 0.45), (0.95, 0.05, 0.3))  # a thumb lying next to the first finger
HAND = (bones['middle_01_l'].head_local - bones['hand_l'].head_local).length + sum(
    bones['middle_0%d_l' % i].length for i in (1, 2, 3))  # from the wrist to the tip of the middle finger


# How far the side of the head is from the middle, behind the ear, on the resting body.
TEMPLE = max(v.co.x for v in mesh.vertices if abs(v.co.y - 0.04) < 0.015 and abs(v.co.z - 0.84) < 0.015)


def ease(t):  # smooth start and stop between 0 and 1
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


last_rotation = {}


def key(frame):
    bpy.context.view_layer.update()
    for b in pb:
        # Keep each rotation on the same side as the last key, or the bone spins the long way round.
        if b.name in last_rotation and last_rotation[b.name].dot(b.rotation_quaternion) < 0:
            b.rotation_quaternion.negate()
        last_rotation[b.name] = b.rotation_quaternion.copy()
        b.keyframe_insert('location', frame=frame)
        b.keyframe_insert('rotation_quaternion', frame=frame)


ACTIONS = {}
fixed = {}  # places that must not move during a clip (hands on the floor or on the bar), found on its first frame


def clip(name, pose, frames=60):
    """One smooth rep, keyed on every frame: the pose amount goes 0, up to 1, back to 0."""
    last_rotation.clear()
    rig.animation_data_create()
    ACTIONS[name] = rig.animation_data.action = bpy.data.actions.new(name)
    for f in range(frames + 1):
        pose((1 - cos(2 * pi * f / frames)) / 2)
        key(f + 1)
    scene.frame_start, scene.frame_end = 1, frames + 1


# ---------- exercises: each clip is named by its exercise id in data/exercises.js ----------
def squat(depth):  # 0 = standing, 1 = bottom
    reset()
    move('pelvis', (0, 0.19 * depth, -0.44 * depth))
    lean('pelvis', 24 * depth)
    for name in ('spine_01', 'spine_02', 'spine_03'):
        lean(name, 5 * depth)
    lean('neck_01', -12 * depth)
    lean('head', -16 * depth)
    plant('l')
    plant('r')
    # Arms hang at the sides when standing and reach forward for balance at the bottom.
    arms(Vector((0.12, 0, -1)).lerp(Vector((0.05, -1, 0.05)), depth),
         Vector((0.1, -0.15, -1)).lerp(Vector((0, -1, 0.12)), depth))


def pushup(depth):  # 0 = arms straight, 1 = chest near the floor
    reset()
    lean('Root', 74 + 16 * depth)  # the straight body tips forward around the toes
    lean('neck_01', -10)
    lean('head', -12)  # look a little ahead of the hands
    for side, s in SIDES:
        aim('foot_' + side, (0, -0.12, -1))  # up on the toes
        aim('ball_' + side, (0, -1, 0))
    ball = place('ball_l')
    move('Root', (0, 0.75 - ball.y, FLOOR + 0.018 - ball.z))  # the balls of the feet stay on one spot
    for side, s in SIDES:
        if ('push-up', side) not in fixed:  # hands go under the shoulders and stay there
            shoulder = place('upperarm_' + side)
            fixed['push-up', side] = Vector((shoulder.x + 0.03 * s, shoulder.y, FLOOR + 0.045))
        reach(side, 'upperarm', 'lowerarm', fixed['push-up', side], (0.7 * s, 1, 0.3))  # elbows back, about 45 degrees out
        hold(side, fingers=(0, -1, -0.18), back=(0.08 * s, 0, 1), curl=-3, together=0.5, thumb=BESIDE)  # palm and fingers flat on the floor


def situp(depth):  # 0 = lying on the back, 1 = sitting up
    reset()
    lean('Root', -90)
    move('Root', (0, -0.2, FLOOR + 0.12))
    lean('pelvis', 52 * ease((depth - 0.25) / 0.75))  # the hips lift the body after the spine has curled
    for name in ('spine_01', 'spine_02', 'spine_03'):
        lean(name, 12 * ease(depth / 0.6))
    lean('neck_01', -6 + 20 * depth)
    for side, s in SIDES:
        plant(side, ankle=(0.12 * s, -0.71, FLOOR + 0.07), pole=(0.1 * s, 0, 1))  # knees up, feet flat
        # Fingertips rest on the head behind the ear, the hand in line with the forearm, elbows wide.
        way = Vector((-0.85 * s, 0.1, 0.5)).normalized()
        wrist = Vector(((TEMPLE + 0.004) * s, 0.04, 0.84)) - way * HAND
        reach(side, 'upperarm', 'lowerarm', carried('head', wrist), carried_way('spine_03', (s, -0.4, 0.4)))
        hold(side, fingers=carried_way('head', way), back=carried_way('head', (0.5 * s, 1, 0)), curl=8, together=0.7, thumb=BESIDE)


def pullup(depth):  # 0 = hanging, 1 = chin over the bar
    reset()
    move('Root', (0, 0, 0.12 + 0.445 * depth))
    lean('Root', -12 * depth)  # lean back so the chin passes behind the bar
    lean('neck_01', -6 * depth)
    for side, s in SIDES:
        aim('thigh_' + side, (0.02 * s, -0.12, -1))  # knees bent, feet behind
        aim('calf_' + side, (0, 0.75, -0.65))
        aim('clavicle_' + side, (s, 0, 0.5 - 0.35 * depth))  # shoulders rise when the arms are overhead
        if ('pull-up', side) not in fixed:  # hands stay on the bar, just outside the shoulders
            fixed['pull-up', side] = place('upperarm_' + side) + Vector((0.09 * s, -0.02, 1)).normalized() * 0.47
        reach(side, 'upperarm', 'lowerarm', fixed['pull-up', side], (s, -0.3, -0.15))
        hold(side, fingers=(0, 0, 1), back=(0, 1, 0), curl=75, together=0.8, thumb=((0.6, 0.6, 0.5), (0.6, 0.75, 0.3), (1, -0.1, 0)))  # a fist around the bar, the thumb beside the first finger


# id: (pose function, check pictures as (frame, camera place, point it looks at), in metres above the floor)
# A bone name in place of the point makes a close-up: the camera place is then counted from that bone.
BUILD = {
    'air-squat': (squat, [(31, (2.4, -3.0, 1.0), (0, 0, 0.75)), (31, (4.0, 0.0, 0.9), (0, 0, 0.75))]),
    'push-up': (pushup, [(1, (2.6, -1.6, 0.7), (0, -0.1, 0.3)), (31, (2.6, -1.6, 0.5), (0, -0.1, 0.2)), (31, (0.9, -2.9, 0.9), (0, 0, 0.15)),
                         (1, (0.45, -0.25, 0.3), 'hand_l'), (31, (0.5, -0.1, 0.03), 'hand_l')]),
    'sit-up': (situp, [(1, (2.7, -1.2, 0.9), (0, 0, 0.25)), (31, (2.7, -1.2, 0.9), (0, 0, 0.4)), (31, (0.5, -2.8, 1.0), (0, 0, 0.5)),
                       (31, (0.5, -0.3, 0.15), 'hand_l'), (31, (0.25, 0.5, 0.2), 'hand_l')]),
    'pull-up': (pullup, [(1, (1.4, -3.7, 1.3), (0, 0, 1.2)), (31, (1.4, -3.7, 1.3), (0, 0, 1.2)), (31, (3.4, -0.9, 1.7), (0, 0, 1.6)),
                         (1, (0.15, -0.55, -0.1), 'hand_l'), (1, (0.3, 0.45, 0.2), 'hand_l')]),
}
for name, (pose, views) in BUILD.items():
    if ONLY in (None, name):
        for zone in list(EXERCISES[name]['main']) + list(EXERCISES[name]['help']):
            assert zone in MUSCLES, '%s names the muscle zone "%s", which MUSCLES does not have' % (name, zone)
        clip(name, pose)
body.hide_viewport = False

# ---------- muscle zones ----------
for muscle, (colour, bone, along, offset, half, radius) in MUSCLES.items():
    values = [0.0] * len(mesh.vertices)
    sided = bone + '_l' in bones
    for side, s in SIDES:
        b = bones[bone + '_' + side] if sided else bones[bone]
        axis = (b.tail_local - b.head_local).normalized()
        centre = b.head_local.lerp(b.tail_local, along) + Vector((offset[0] * s, offset[1], offset[2]))
        for v in mesh.vertices:
            if v.co.x * s < 0:
                continue
            d = v.co - centre
            a = d.dot(axis)
            edge = 1 - (a / half) ** 2 - ((d - a * axis).length / radius) ** 2  # 0 at the blob edge, 1 at its centre
            values[v.index] = max(values[v.index], ease(edge / 0.5))
    mesh.attributes.new('_' + muscle, 'FLOAT', 'POINT').data.foreach_set('value', values)

# ---------- the pull-up bar ----------
bar = None
if ('pull-up', 'l') in fixed:
    # The bar runs through the middle of the fist: the centre of the circle through three joints of a finger.
    pullup(0)
    (ay, az), (by, bz), (cy, cz) = (place('middle_0%d_l' % i).yz for i in (1, 2, 3))
    d = 2 * (ay * (bz - cz) + by * (cz - az) + cy * (az - bz))
    a2, b2, c2 = ay * ay + az * az, by * by + bz * bz, cy * cy + cz * cz
    y = (a2 * (bz - cz) + b2 * (cz - az) + c2 * (az - bz)) / d
    z = (a2 * (cy - by) + b2 * (ay - cy) + c2 * (by - ay)) / d
    room = ((ay - y) ** 2 + (az - z) ** 2) ** 0.5 - 0.016  # from the bar's surface to the middle of a finger
    assert 0.006 < room < 0.016, 'the fist does not fit the bar: %.3f m between the bar and the finger bones' % room
    bm = bmesh.new()
    for a, b, radius in (((-0.7, y, z), (0.7, y, z), 0.016), ((-0.7, y, FLOOR), (-0.7, y, z), 0.03), ((0.7, y, FLOOR), (0.7, y, z), 0.03)):
        a, b = Vector(a), Vector(b)
        bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=radius, radius2=radius, depth=(b - a).length,
                              matrix=Matrix.Translation((a + b) / 2) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4())
    bar = bpy.data.objects.new('Bar', bpy.data.meshes.new('Bar'))
    bm.to_mesh(bar.data)
    bm.free()
    scene.collection.objects.link(bar)
    bar.parent = rig

# Stand the figure on the floor.
rig.location.z = -FLOOR


# ---------- check pictures ----------
def picture(label, place_, look, colours):
    paint = mesh.color_attributes.get('check') or mesh.color_attributes.new('check', 'FLOAT_COLOR', 'POINT')
    for i, c in enumerate(colours):
        paint.data[i].color = (*c, 1)
    mesh.color_attributes.active_color = paint
    cam = scene.camera
    cam.location = place_
    cam.rotation_euler = (Vector(look) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.filepath = os.path.join(PREVIEW, label + '.png')
    bpy.ops.render.render(write_still=True)


def zone(name):
    return [d.value for d in mesh.attributes['_' + name].data]


if PREVIEW:
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.color_type = 'VERTEX'
    scene.render.resolution_x, scene.render.resolution_y = 560, 560
    scene.camera = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
    scene.collection.objects.link(scene.camera)
    grey = Vector((0.6, 0.6, 0.6))
    floor = bpy.data.objects.new('floor', bpy.data.meshes.new('floor'))  # only in the pictures, never exported
    floor.data.from_pydata([(-3, -3, 0), (3, -3, 0), (3, 3, 0), (-3, 3, 0)], [], [(0, 1, 2, 3)])
    scene.collection.objects.link(floor)

    for name, (pose, views) in BUILD.items():
        if name not in ACTIONS:
            continue
        rig.animation_data.action = ACTIONS[name]
        rig.animation_data.action_slot = ACTIONS[name].slots[0]
        if bar:
            bar.hide_render = name != 'pull-up'
        # Main muscles full red, helping muscles half red, as in the app.
        strength = [0.0] * len(mesh.vertices)
        for zones, weight in ((EXERCISES[name]['main'], 1.0), (EXERCISES[name]['help'], 0.5)):
            for z_name in zones:
                strength = [max(a, weight * b) for a, b in zip(strength, zone(z_name))]
        colours = [grey.lerp(Vector((0.9, 0.1, 0.1)), r) for r in strength]
        for i, (frame, place_, look) in enumerate(views):
            scene.frame_set(frame)
            # Self-check: on a floor exercise the lowest point of the body rests on the floor, not above or through it.
            shaped = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
            v = min(shaped.data.vertices, key=lambda v: (shaped.matrix_world @ v.co).z)
            lowest = (shaped.matrix_world @ v.co).z
            part = max((g.weight, body.vertex_groups[g.group].name) for g in v.groups if body.vertex_groups[g.group].name in bones)[1]
            print('LOWEST %s frame %d: %.3f m, on %s' % (name, frame, lowest, part))
            assert name == 'pull-up' or abs(lowest) < 0.03, '%s floats or sinks: %s is at %.3f m' % (name, part, lowest)
            if isinstance(look, str):  # a close-up: the camera sits at this offset from a bone and looks at it
                look = rig.matrix_world @ pb[look].matrix.to_translation()
                place_ = look + Vector(place_)
            picture('%s_%d' % (name, i + 1), place_, look, colours)

    if not ONLY:  # every zone in its own colour on the resting body, front and back
        rig.animation_data.action = None
        reset()
        if bar:
            bar.hide_render = True
        colours = [grey.copy() for _ in mesh.vertices]
        for muscle, spec in MUSCLES.items():
            for i, value in enumerate(zone(muscle)):
                if value > 0:
                    colours[i] = colours[i].lerp(Vector(spec[0]), value)
        picture('zones_front', (0.9, -3.7, 1.0), (0, 0, 0.95), colours)
        picture('zones_back', (-0.9, 3.7, 1.0), (0, 0, 0.95), colours)
    mesh.color_attributes.remove(mesh.color_attributes['check'])

# ---------- export ----------
if not ONLY:
    bpy.ops.object.select_all(action='DESELECT')
    for o in (body, rig, bar):
        if o:
            o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_attributes=True,
                              export_animation_mode='ACTIONS', export_materials='NONE',
                              export_texcoords=False, export_morph=False)
    print('BUILT', OUT, os.path.getsize(OUT), 'bytes')
print('CLIPS', list(ACTIONS))
