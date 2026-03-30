{{ config(materialized='table') }}


with unpivoted_medals as (
    select sport_name, games_info, event_name, gold_winner as medalist_name, 'Gold' as medal_type 
    from {{ ref('stg_medals') }}
    
    union all
    
    select sport_name, games_info, event_name, silver_winner as medalist_name, 'Silver' as medal_type 
    from {{ ref('stg_medals') }}
    
    union all
    
    select sport_name, games_info, event_name, bronze_winner as medalist_name, 'Bronze' as medal_type 
    from {{ ref('stg_medals') }}
),

sports_dim as (
    select * from {{ ref('dim_sport') }}
)


select
   
    row_number() over (order by u.games_info, s.sport_id) as medal_id,
    s.sport_id,          
    u.games_info,
    u.medalist_name,
    u.medal_type
from unpivoted_medals u

left join sports_dim s 
    on u.sport_name = s.sport_name 
    and u.event_name = s.event_name

where u.medalist_name is not null