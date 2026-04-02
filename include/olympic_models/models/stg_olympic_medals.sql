with raw_data as (
    select * from {{ ref('olympic_medals') }}
)

select
    sport_name,
    games,
    event_name,
    gold_winner,
    silver_winner,
    bronze_winner
from raw_data