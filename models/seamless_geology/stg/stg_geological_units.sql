-- 凡例を結合する。座標は元の JGD2000 の経度・緯度のまま
SELECT
    u.OGC_FID AS feature_index,
    u.symbol,
    l.formationAge_ja AS formation_age,
    l.formationAge_en AS formation_age_en,
    l.group_ja AS rock_group,
    l.group_en AS rock_group_en,
    l.lithology_ja AS lithology,
    l.lithology_en AS lithology_en,
    printf('#%02x%02x%02x', l.r, l.g, l.b) AS color,
    ST_GeomFromWKB(ST_AsWKB(u.geom)) AS geometry
FROM {{ ref('raw_geological_units') }} AS u
LEFT JOIN {{ ref('raw_geological_legends') }} AS l ON l.symbol = u.symbol
