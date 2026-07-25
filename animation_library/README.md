# Animation Library (source clips — NOT in the Godot project on purpose)
Raw downloaded animation files (Mixamo FBX, BVH, sampler packs) live here.
Godot never scans this folder; Blender reads from it for retargeting.

Convention: mixamo/<action_name>.fbx  (e.g. mixamo/driving.fbx, mixamo/victory_dance.fbx)
Download settings that work: FBX Binary, Without Skin, Keyframe Reduction none.

Pipeline: clip here -> Blender retarget onto the racer's UniRig skeleton ->
clean -> export inside the racer GLB as an animation -> Godot AnimationTree.
See animal-kart/docs/GODOT_MOVEMENT_KNOWLEDGE.md before doing any of this.
