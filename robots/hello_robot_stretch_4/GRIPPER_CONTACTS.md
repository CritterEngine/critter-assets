# Stretch 4 gripper contacts

Both robot variants separate the circular pads, their mounts, and the spring strips into convex collision meshes. The strips retain their open gap; a single convex mesh would fill that gap with invisible contact geometry. Existing visual meshes and inertias are unchanged.

- Pads: sliding friction 2 (retained from the original pads), torsional friction 0.035, four-dimensional contact, contact time constant 0.005 seconds.
- Supports and mounts: sliding friction 0.2, three-dimensional contact (no artificial twisting or rolling resistance).
- Both use contact priority 2 so a default-priority object's higher friction does not replace the support setting.
- Finger actuators: force limit +/-2 Nm, position gain 50, velocity gain 2, joint damping 0.2. The former +/-30 Nm cap could eject the can or deflect the arm during closure.
- The existing grasp target site and its position are unchanged. No extra model metadata or control-panel settings are required.

These are simulation starting parameters, not measurements of the hardware or its pad material. The fingers remain rigid approximations of flexible spring strips.

Regenerate the convex pieces with `python scripts/generate_stretch4_gripper_collisions.py` (uses NumPy and SciPy). It decomposes the authored planar strip surfaces without bridging gaps, and separates the existing fingertip collision mesh into pad and mount components. No source visual mesh is modified.

The recycling example supplies centered side-grasp poses for its can, closes over 1.5 seconds, and lifts 12 cm before driving. Placement arm moves use four-second transitions. Relative IK lifts retain their initial orientation. These use existing pose and controller fields.
