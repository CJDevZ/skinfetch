execute unless score #time skinfetch.tmp matches 1 run return run scoreboard players set #time skinfetch.tmp 1
scoreboard players set #time skinfetch.tmp 0

execute unless data storage skinfetch:data queue[] run return 1
data modify storage skinfetch:tmp body set from storage skinfetch:data queue[0]
data remove storage skinfetch:data queue[0]
http store skinfetch:tmp response callback skinfetch:callback body storage skinfetch:tmp body headers value {"Content-Type":"application/json"} send "https://skinfetch.lotty.dev/fetch" POST
