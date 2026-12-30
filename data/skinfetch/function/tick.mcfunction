execute unless data storage skinfetch:data queue[] run return 1
data modify storage skinfetch:tmp body set from storage skinfetch:data queue[0]
data remove storage skinfetch:data queue[0]
http store skinfetch:tmp response callback skinfetch:callback body storage skinfetch:tmp body headers value {"Content-Type":"application/json"} send "https://skinfetch.lotty.dev/fetch" POST
