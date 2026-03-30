{{ config(materialized='view') }}

with raw_data as (
    select * from {{ ref('olympic_medals') }}
)

select 
    "0" as sport_name,
    "1" as games,
    "2" as event_name,
    "3" as gold_winner,
    "4" as silver_winner,
    "5" as bronze_winner
from raw_data
where "0" is not null and "1" != 'Games'