SELECT g.*, s.source_url, s.sha256 AS source_sha256, s.map_updated_date
FROM {{ ref('stg_geological_units') }} AS g
CROSS JOIN {{ ref('seamless_geology_stg_source_file') }} AS s
ORDER BY ST_Hilbert(g.geometry, {'min_x': 122, 'min_y': 20, 'max_x': 154, 'max_y': 46}::BOX_2D)
