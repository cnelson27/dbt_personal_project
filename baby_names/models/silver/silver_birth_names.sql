WITH BIRTH_COUNTS AS (
    SELECT
        BIRTH_NAMES.state_abbreviation
        , ST_ABBREV.state_name
        , BIRTH_NAMES.year
        , NULLIF(TRIM(REPLACE(BIRTH_NAMES.name, CHR(160), ' ')), '') AS name
        , BIRTH_NAMES.sex
        , TRY_CAST(BIRTH_NAMES.birth_count AS BIGINT) AS birth_count
        , TOT_BIRTHS.births AS total_births
    FROM {{ref('bronze_birth_names')}} AS BIRTH_NAMES
    INNER JOIN {{ref('bronze_state_abbreviation')}} AS ST_ABBREV
        ON BIRTH_NAMES.state_abbreviation = ST_ABBREV.state_abbreviation
    INNER JOIN {{ref('bronze_state_births')}} AS TOT_BIRTHS
        ON TOT_BIRTHS.state_abbreviation = BIRTH_NAMES.state_abbreviation
        AND TOT_BIRTHS.year = BIRTH_NAMES.year
        AND TOT_BIRTHS.sex = BIRTH_NAMES.sex
)
SELECT
    state_abbreviation
    , state_name
    , year
    , name
    , sex
    , birth_count
    , CASE
        WHEN CAST(total_births AS INTEGER) > 0
            THEN CAST(birth_count AS FLOAT) / CAST(total_births AS FLOAT)
        ELSE 0
    END AS percent_of_total_births
FROM BIRTH_COUNTS
WHERE name IS NOT NULL
    AND birth_count IS NOT NULL