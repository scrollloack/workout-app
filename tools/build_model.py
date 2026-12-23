"""Builds assets/human.glb: a rigged human with exercise clips and muscle zones.

Needs Blender with the MPFB add-on. Run from the project folder:
  blender --background --python tools/build_model.py
Add "-- <folder>" to also save check pictures into that folder.
"""
import os
import sys
from math import cos, pi, radians, sqrt

import bpy
from mathutils import Matrix, Vector
from bl_ext.blender_org.mpfb.services.exportservice import ExportService
from bl_ext.blender_org.mpfb.services.humanservice import HumanService
from bl_ext.blender_org.mpfb.services.targetservice import TargetService

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'human.glb')
PREVIEW = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else None
FPS = 30

# Muscle zones, as soft blobs placed on the resting body.
# name: [(bone, place along the bone 0..1, offset in metres (x = outward, y = back, z = up), half length, radius)]
# A bone name without a side means the left and right bone.
MUSCLES = {
    'quads': [('thigh', 0.48, (0.01, -0.05, 0.0), 0.22, 0.11)],
    'glutes': [('thigh', 0.0, (-0.02, 0.085, 0.03), 0.13, 0.115)],
    'hams': [('thigh', 0.5, (0.0, 0.06, 0.0), 0.17, 0.075)],
    'lowback': [('spine_01', 0.5, (0.05, 0.085, 0.0), 0.12, 0.075)],
}

# ---------- body and rig ----------
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
scene = bpy.context.scene
scene.render.fps = FPS

macro = TargetService.get_default_macro_info_dict()
macro.update(gender=1.0, muscle=0.85, weight=0.45)
body = HumanService.create_human(detailed_helpers=False, feet_on_ground=False, macro_detail_dict=macro)
rig = HumanService.add_builtin_rig(body, 'game_engine')
TargetService.bake_targets(body)
ExportService.bake_modifiers_remove_helpers(body, bake_masks=True, remove_helpers=True)
body.name, rig.name = 'Body', 'Rig'
assert body.matrix_local == Matrix.Identity(4), 'body must sit at the rig origin'

pb, bones = rig.pose.bones, rig.data.bones
for b in pb:
    b.rotation_mode = 'QUATERNION'
body.hide_viewport = True  # skip re-skinning the mesh on every pose step


# ---------- posing tools (all in the rig's own space: -y is forward, z is up) ----------
def reset():
    for b in pb:
        b.location, b.rotation_quaternion, b.scale = (0, 0, 0), (1, 0, 0, 0), (1, 1, 1)


def move(name, delta):
    bpy.context.view_layer.update()
    pb[name].matrix = Matrix.Translation(Vector(delta)) @ pb[name].matrix


def turn(name, rotation):  # rotate a bone around its own joint
    b = pb[name]
    joint = Matrix.Translation(b.matrix.to_translation())
    b.matrix = joint @ rotation @ joint.inverted() @ b.matrix


def lean(name, degrees):  # + tilts forward, - tilts back
    bpy.context.view_layer.update()
    turn(name, Matrix.Rotation(radians(degrees), 4, 'X'))


def aim(name, direction):  # point a bone along a direction
    bpy.context.view_layer.update()
    now = pb[name].matrix.to_quaternion() @ Vector((0, 1, 0))
    turn(name, now.rotation_difference(Vector(direction).normalized()).to_matrix().to_4x4())


def level(name):  # give a bone back its resting direction and roll, at the place it is now
    bpy.context.view_layer.update()
    m = bones[name].matrix_local.copy()
    m.translation = pb[name].matrix.to_translation()
    pb[name].matrix = m


def plant(side, knee_out=0.25):
    """Bend one leg so its foot stays flat where it stands at rest. Knees go forward and a little outward."""
    bpy.context.view_layer.update()
    hip, ankle = pb['thigh_' + side].matrix.to_translation(), bones['foot_' + side].head_local
    a, b = bones['thigh_' + side].length, bones['calf_' + side].length
    to_ankle = ankle - hip
    d = min(to_ankle.length, a + b - 1e-4)
    u = to_ankle.normalized()
    along = (a * a - b * b + d * d) / (2 * d)
    pole = Vector((knee_out if side == 'l' else -knee_out, -1, 0))
    pole = (pole - pole.dot(u) * u).normalized()
    knee = hip + u * along + pole * sqrt(max(0.0, a * a - along * along))
    aim('thigh_' + side, knee - hip)
    aim('calf_' + side, ankle - knee)
    level('foot_' + side)
    bpy.context.view_layer.update()
    assert (pb['foot_' + side].matrix.to_translation() - ankle).length < 2e-3, 'foot slipped: the pose is out of reach'


def arms(upper, fore):  # directions for the left arm; the right arm mirrors them
    for side, s in (('l', 1), ('r', -1)):
        aim('upperarm_' + side, (upper[0] * s, upper[1], upper[2]))
        aim('lowerarm_' + side, (fore[0] * s, fore[1], fore[2]))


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


def clip(name, pose, frames):
    """One smooth rep, keyed on every frame: the pose amount goes 0, up to 1, back to 0."""
    last_rotation.clear()
    rig.animation_data_create()
    rig.animation_data.action = bpy.data.actions.new(name)
    for f in range(frames + 1):
        pose((1 - cos(2 * pi * f / frames)) / 2)
        key(f + 1)
    scene.frame_start, scene.frame_end = 1, frames + 1


# ---------- exercises ----------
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


clip('squat', squat, 60)
body.hide_viewport = False

# ---------- muscle zones ----------
mesh = body.data
for muscle, blobs in MUSCLES.items():
    values = [0.0] * len(mesh.vertices)
    for bone, along, offset, half, radius in blobs:
        sided = bone + '_l' in bones
        for s in (1, -1):
            b = bones[bone + ('_l' if s > 0 else '_r')] if sided else bones[bone]
            axis = (b.tail_local - b.head_local).normalized()
            centre = b.head_local.lerp(b.tail_local, along) + Vector((offset[0] * s, offset[1], offset[2]))
            for v in mesh.vertices:
                if v.co.x * s < 0:
                    continue
                d = v.co - centre
                a = d.dot(axis)
                edge = 1 - (a / half) ** 2 - ((d - a * axis).length / radius) ** 2  # 0 at the blob edge, 1 at its centre
                t = min(1.0, max(0.0, edge / 0.5))
                values[v.index] = max(values[v.index], t * t * (3 - 2 * t))
    mesh.attributes.new('_' + muscle, 'FLOAT', 'POINT').data.foreach_set('value', values)

# Stand the figure on the floor.
rig.location.z = -min(v.co.z for v in mesh.vertices)

# ---------- check pictures ----------
if PREVIEW:
    paint = mesh.color_attributes.new('check', 'FLOAT_COLOR', 'POINT')
    zone = lambda name: [d.value for d in mesh.attributes['_' + name].data]
    for i, (q, g, h, l) in enumerate(zip(zone('quads'), zone('glutes'), zone('hams'), zone('lowback'))):
        r = max(q, g, 0.5 * h, 0.5 * l)  # main muscles full red, helping muscles half
        paint.data[i].color = (0.6 + 0.3 * r, 0.6 - 0.5 * r, 0.6 - 0.5 * r, 1)
    mesh.color_attributes.active_color = paint
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.color_type = 'VERTEX'
    scene.render.resolution_x, scene.render.resolution_y = 460, 560
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
    scene.collection.objects.link(cam)
    scene.camera = cam
    for label, frame, place in (('stand_front', 1, (1.6, -3.4, 1.0)), ('stand_back', 1, (-1.6, 3.4, 1.0)),
                                ('bottom_front', 31, (2.4, -3.0, 1.0)), ('bottom_side', 31, (4.0, 0.0, 0.9))):
        scene.frame_set(frame)
        cam.location = place
        cam.rotation_euler = (Vector((0, 0, 0.75)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
        scene.render.filepath = os.path.join(PREVIEW, 'check_' + label + '.png')
        bpy.ops.render.render(write_still=True)
    mesh.color_attributes.remove(paint)

# ---------- export ----------
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True)
rig.select_set(True)
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_attributes=True,
                          export_animation_mode='ACTIONS', export_materials='NONE',
                          export_texcoords=False, export_morph=False)
print('BUILT', OUT, os.path.getsize(OUT), 'bytes; verts', len(mesh.vertices),
      'z range', round(min(v.co.z for v in mesh.vertices), 3), round(max(v.co.z for v in mesh.vertices), 3),
      'thigh joint z', round(bones['thigh_l'].head_local.z, 3))
