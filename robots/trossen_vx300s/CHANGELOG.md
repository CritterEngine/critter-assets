# Changelog – ViperX 300 6DOF Description

All notable changes to this model will be documented in this file.

## Critter finger reset and contact calibration

- Start the slides at their home coordinates (+24 and -24 mm). Matching body offsets preserve the original jaw positions at every commanded coordinate.
- Removed the out-of-range pad impedance override. The pads use MuJoCo's default contact impedance. Friction, contact dimensions, solver reference, actuator gains and travel limits are unchanged.

## [2023-12-05]
- Initial release.
