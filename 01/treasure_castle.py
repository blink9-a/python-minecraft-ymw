from mcpi.minecraft import Minecraft
from mcpi import block

mc = Minecraft.create()

pos = mc.player.getTilePos()

x = pos.x
y = pos.y
z = pos.z

width = 15
depth = 15
height = 8

GOLD = block.GOLD_BLOCK
DIAMOND = block.DIAMOND_BLOCK
AIR = block.AIR

for i in range(width + 1):
    for k in range(depth + 1):
        mc.setBlock(x + i, y, z + k, GOLD)

for i in range(width + 1):
    for j in range(1, height + 1):
        for k in range(depth + 1):
            mc.setBlock(x + i, y + j, z + k, GOLD)

for i in range(1, width):
    for j in range(1, height):
        for k in range(1, depth):
            mc.setBlock(x + i, y + j, z + k, AIR)

for i in range(6, 9):
    for j in range(1, 5):
        mc.setBlock(x + i, y + j, z, AIR)

for i in range(3, 5):
    for j in range(1, 13):
        for k in range(-1, 1):
            mc.setBlock(x + i, y + j, z + k, GOLD)
            mc.setBlock(x + i + 8, y + j, z + k, GOLD)

for i in range(3, 12, 8):
    for k in range(3, 12, 8):
        mc.setBlock(x + i, y + 1, z + k, DIAMOND)

for i in range(6, 9):
    for j in range(1, 3):
        for k in range(6, 9):
            mc.setBlock(x + i, y + j, z + k, DIAMOND)
