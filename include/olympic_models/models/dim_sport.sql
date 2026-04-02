{{ config(materialized='table') }}

with stg_medals as (
    select * from {{ ref('stg_olympic_medals') }}
),

unique_sports as (
    select distinct
        sport_name,
        event_name
    from stg_medals
    where event_name is not null
)

select
    row_number() over (order by sport_name, event_name) as sport_id,
    sport_name,
    event_name
from unique_sports