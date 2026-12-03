# Haines Highway: bounded borehole non-detections

All **95 actual hollow-stem-auger logs** supplied in Appendix B are staged. The
report explicitly says no permafrost was encountered in any test boring (PDF
p15). Each row means “not found down to this investigated bottom”; it says
nothing about deeper ground. Hole 150, for example, reached 12 feet
(365.76 cm) on 22 April 2006 before boulder refusal. Its exact thaw and
permafrost depths remain empty. Seasonal frost described in some April logs is
not reclassified as permafrost.

Eight holes have recovered individual map positions. The remaining 87 retain
their exact native station/offset and use **explicit corridor-level support**,
as directed by the maintainer: one real Alaska DOT milepost 14 coordinate
represents the whole report corridor, MP3.5–25.3. These 87 positions are **not
individual hole coordinates**. CS/CI/CF and a conservative 20 km spatial support
radius make this limitation machine-readable. They preserve useful dated
observations for review, but cannot support fine-scale maps or grid analyses.

The source narrative counts 43 + 63 = 106 borings. The actual accessible appendix
contains 43 auger logs dated 2005 and 52 dated 2006: 95, not 106. It separately
supplies 21 pit logs, including one misleadingly headed HOLE #138 whose method
explicitly says Test Pit. Those 21 are fully extracted in the audit and are not
silently covered by the report's statement about test borings. Eleven
narrative-only boring records are not manufactured. No undrilled ND map symbol
or unexcavated NE pit is made into an observation.

## Original evidence and reuse

DOWL HKM (2009), *Geotechnical Report: Haines Highway, Mileposts 3.5 to 25.3*,
January 2009, Alaska DOT&PF Project 68606.
[Original public report](https://dot.alaska.gov/sereg/projects/haines_hwy/assets/GEOTECH_REPORT042114.pdf).
SHA-256 `d8d8fd5d5a77417569a3ba8d26fdd2313a0f9e295743671c4b763cbefb4d6d94`.
Source extraction date: 2 December 2026. The complete engineering report is not
redistributed. No report-specific factual-extraction prohibition was identified;
no general open license is asserted. Both release and permission clearance are
`needs_review`, with the final decision reserved for the maintainer.

The original says locations were not surveyed and their approximate positions
are on the plans (PDF p16). The original position recovery uses the **historical
road**, before later highway realignment. Control imagery is Wolken, Wikstrom
Jones, Whorton, Gould and Hendricks (2017), *Photogrammetric data of the Haines
Highway corridor: May 26, 2014*, DGGS RDF2017-6,
[doi:10.14509/29736](https://doi.org/10.14509/29736).
[DGGS terms](https://dggs.alaska.gov/webpubs/metadata/RDF2017-6.faq.html) require
attribution and a description of modifications; no State approval is implied.
These imagery terms do not establish rights to the engineering report. The
review control map overlays recovered points on an unmodified DGGS WMS crop.

The corridor reference is Alaska DOT&PF Route Data, Milepost layer 9,
OBJECTID3394, Haines Highway route `2021017X000`, MP14. Its exact provider
attributes, location, retrieval date, service URL and support definition are in
`corridor_representative.json`. The modern reference is used only as a named
corridor position, never as evidence of an individual 2005/2006 hole position.

## Reproduce and review

Run `python process_dowl_2009_haines.py`, then `python plot_validation.py`.
`extracted_profiles.csv` preserves all 116 actual dated profiles, measured
bottoms in original feet, page numbers, station/offset, method and refusal notes.
`processing_audit.csv` accounts for every extracted profile. Feet convert
exactly by 30.48 cm/ft; the profile bottom is `obs_limit`, never a boundary depth.

`plan_coordinate_controls.json` and `digitized_boreholes.csv` contain every
manual coordinate input. Original plans are rendered at 100 dpi (1700×1100 px).
The 400 ft scale bar spans 200 px, so 0.6096 m/px. A visible red roof anchors
sheet 41 to historical georeferenced imagery. Drawn north axes and identical
labelled station matchlines transfer that frame through sheets37–42. Two other
roofs are independent checks; residuals and actual station coordinates are
recomputed in `coordinate_checks.json`. Conservative 75 m location support is
assigned to the eight approximate hole positions; this is an analyst estimate,
not survey accuracy. The north arrow's long thin point indicates north; its
thick tail must not be used as the arrowhead.

Run `python reproduce_coordinate_controls.py /path/original.pdf /temporary/review`
with Poppler on PATH (or `--pdftoppm /path/to/pdftoppm`) to verify original bytes,
render the six plans, download the attributed historical control imagery, and
reconstruct control overlays. Do not commit the full original report.
`validation_plot_data.csv` is the exact retained-row plotting table;
`validation_map.png` distinguishes individual points from shared corridor support
and shows investigation limits separately. `coordinate_control_map.png` shows
the eight map-recovered points on the historical highway. No field is plotted as
an exact permafrost boundary.

From the repository root, run
`python scripts/audit_source_overlap.py data/DOWL_2009_Haines` for the baseline
source identity/date screen. Proximity is a review lead, never an automatic
deletion rule. Corridor-supported rows are especially unsuitable for interpreting
point-to-point proximity as duplicate evidence.
