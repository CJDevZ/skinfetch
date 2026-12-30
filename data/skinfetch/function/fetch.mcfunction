loot replace entity 35eba047-7d5a-461b-b1b2-bef1bd220ed2 contents loot skinfetch:profile
data modify storage skinfetch:tmp data set value {textures:{},part:"torso"}
data modify storage skinfetch:tmp data.textures set from entity 35eba047-7d5a-461b-b1b2-bef1bd220ed2 item.components."minecraft:profile".properties[{name:"textures"}].value

data modify storage skinfetch:data queue append from storage skinfetch:tmp data
#data modify storage skinfetch:tmp data.part set value "head"
#data modify storage skinfetch:data queue append from storage skinfetch:tmp data
data modify storage skinfetch:tmp data.part set value "left_arm"
data modify storage skinfetch:data queue append from storage skinfetch:tmp data
data modify storage skinfetch:tmp data.part set value "right_arm"
data modify storage skinfetch:data queue append from storage skinfetch:tmp data
data modify storage skinfetch:tmp data.part set value "left_leg"
data modify storage skinfetch:data queue append from storage skinfetch:tmp data
data modify storage skinfetch:tmp data.part set value "right_leg"
data modify storage skinfetch:data queue append from storage skinfetch:tmp data
