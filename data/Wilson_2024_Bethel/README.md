# Wilson_2024_Bethel

Wilson, P., Jones, B. and Kanevskiy, M. (2024). Synthesis of near surface permafrost borehole information from Bethel Geotechnical Reports (1967-2004). https://doi.org/10.18739/A2P55DJ80

['Use explicit source permafrost state:1 presence,0 bounded non-detection,999 unknown. Unknown is not absence.', 'Frozen-ground top may include winter frost or discontinuous frozen sections; preserve native depths as provenance, not exact thaw/permafrost boundaries. Presence records use UB with profile bottom as conservative limit; no invented exact boundary.', 'Total hole depth bounds non-detections (LB/PB). Positive source state is kept even if frozen depth detail is missing.']

['Parse source drilling date MM/DD/YYYY; two backslash-separated dates are unambiguous November1988 and normalized with RC. Do not use report year as sampling year.']

['Use each borehole native latitude/longitude from synthesis. Metadata identifies coordinates per borehole but does not give a horizontal accuracy or datum.']

['Read EML definitions and missing code999; preserve original fields and all excluded rows with reasons.']

['Synthesis compiles historical original logs; its permafrost classifications are not independent modern thermal confirmation.', 'Methods unavailable in synthesis; unknown/MU. Source frozen-bottom markers > and .> remain native text; do not manufacture bottom depths.', 'CC0 per Arctic Data Center metadata; original reports may have their own terms.']

['Python standard library.']


Coordinate provenance: EML methods describe individual boreholes digitized by source authors from report maps in ArcGIS Pro3.4; unknown horizontal accuracy. Repeated Site_IDs identify different projects/holes, not duplicates. Append source FID to avoid ambiguous station IDs.

Correction: FID688 (2004-DOT-TH04-96) has synthesis bottom6.1m shallower than its6.9m permafrost top. Original MATERIAL_SITE_INVESTIGATION_SOUTHEAST_AND_SOUTHWEST_PROPERTY_BETHEL_AIRPORT.pdf, Table A-01 PDF25 and original log PDF32, both show30ft=9.144m. Source permafrost top22.5ft rounds to6.9m as in synthesis. Use corrected bottom914.4cm with RC, preserve native6.1m. Original https://arcticdata.io/metacat/d1/mn/v2/object/urn:uuid:14060075-1e01-4ba5-9d0b-1143b6dc0d18 . Report downloaded and inspected2026-12-07.
