import slpp
from slpp import slpp as lua

test_str = """
{
    ["Metadata/Items/Gems/SkillGemFireball"] = {
        name = "Fireball",
        reqInt = 100,
        tags = { fire = true }
    }
}
"""

print(lua.decode(test_str))
