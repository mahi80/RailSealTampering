# Dataset and annotation schema

## YOLO detection labels
One text file per image, one object per line:

class_id center_x center_y width height

All coordinates are normalised to the image dimensions. Initial class map:
- 0: seal

The initial synthetic generator creates only class 0. Do not interpret this as a final class taxonomy.

## Companion metadata (proposed)
Store one JSON record per source image with:
- image_id
- source_id and collection_session_id
- seal_family and manufacturer/model when known
- capture_device, lens, distance, angle and lighting
- environment tags (rain, dust, glare, occlusion, low_light)
- serial_number_ground_truth (restricted where needed)
- barcode_payload_ground_truth (if applicable)
- condition_label and adjudication_status
- annotator_id, reviewer_id and annotation_version
- consent_or_authorisation_reference
- data_owner, permitted_use and retention_policy

## Split policy
Split by physical seal identity, capture session, site and time. Keep the locked test set separate from training and tuning. Do not randomly split near-duplicate video frames across sets.

## Label quality
Use two independent annotators for security-relevant labels and expert adjudication for disagreements. Record unknown/ambiguous cases rather than forcing a tamper label.
