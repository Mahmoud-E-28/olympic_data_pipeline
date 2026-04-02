with cleaned_data as (
    select 
        CASE 
            WHEN sport_name = 'Men' THEN 'Athletics (Men)'
            WHEN sport_name = 'Women' THEN 'Athletics (Women)'
            ELSE COALESCE(sport_name, 'Unknown')
        END as sport,
        games as games_info,
        gold_winner,
        silver_winner,
        bronze_winner
    from {{ ref('stg_olympic_medals') }}
)


select 
    sport, 
    games_info, 
    'Gold' as medal_type,
    count(gold_winner) as medal_count
from cleaned_data 
group by sport, games_info 

union all


select 
    sport, 
    games_info, 
    'Silver' as medal_type,
    count(silver_winner) as medal_count
from cleaned_data 
group by sport, games_info

union all


select 
    sport, 
    games_info, 
    'Bronze' as medal_type,
    count(bronze_winner) as medal_count
from cleaned_data 
group by sport, games_info