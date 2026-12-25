SELECT
    OGC_FID AS feature_index,
    Major_Code AS line_type_code,
    Legend_J AS line_type,
    Legend_E AS line_type_en,
    ST_GeomFromWKB(ST_AsWKB(geom)) AS geometry
FROM {{ ref('raw_geological_lines') }}
