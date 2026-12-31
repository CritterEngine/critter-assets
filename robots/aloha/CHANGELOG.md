# Changelog – ALOHA Description

All notable changes to this model will be documented in this file.

## Critter startup pose

- Set the body transforms and matching joint references to the existing Menagerie `neutral_pose`. This keeps absolute joint targets unchanged and separates the arms at reset.
- Added `home` with the same positions and controls for controllers that select a named ready pose. For a powered hold in native MuJoCo, reset to that keyframe. A bare data reset leaves actuator controls at zero.
- The six arm angles follow the [Interbotix start pose](https://github.com/Interbotix/aloha/blob/main/aloha/constants.py) and [staging sequence](https://github.com/Interbotix/aloha/blob/main/scripts/record_episodes.py). The two coupled slides per hand retain Menagerie's positive displacement convention.

## [2024-02-05]
- Initial release.
