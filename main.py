def on_on_overlap(sprite, otherSprite):
    game.over(False)
sprites.on_overlap(SpriteKind.player, SpriteKind.player, on_on_overlap)

def on_on_overlap2(sprite2, otherSprite2):
    global offsetX, offsetY
    info.change_score_by(1)
    sprite2.start_effect(effects.ashes, 200)
    otherSprite2.set_position(Math.idiv(randint(6, 156), 6) * 6,
        Math.idiv(randint(6, 114), 6) * 6)
    list2.append(sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . 3 3 3 3 3 3 . . . . .
                . . . . . 3 3 3 3 3 3 . . . . .
                . . . . . 3 3 3 3 3 3 . . . . .
                . . . . . 3 3 3 3 3 3 . . . . .
                . . . . . 3 3 3 3 3 3 . . . . .
                . . . . . 3 3 3 3 3 3 . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            SpriteKind.player))
    if len(list2) == 2:
        if dir2 == 0:
            offsetX = -6
            offsetY = 0
        elif dir2 == 1:
            offsetX = 6
            offsetY = 0
        elif dir2 == 2:
            offsetX = 0
            offsetY = -6
        else:
            offsetX = 0
            offsetY = 6
    else:
        offsetX = list2[len(list2) - 2].x - list2[len(list2) - 3].x
        offsetY = list2[len(list2) - 2].y - list2[len(list2) - 3].y
    list2[len(list2) - 1].x = list2[len(list2) - 2].x + offsetX
    list2[len(list2) - 1].y = list2[len(list2) - 2].y + offsetY
sprites.on_overlap(SpriteKind.player, SpriteKind.food, on_on_overlap2)

lastDir = 0
offsetY = 0
offsetX = 0
dir2 = 0
list2: List[Sprite] = []
scene.set_background_color(15)
mySprite = sprites.create(img("""
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . 3 3 3 3 3 3 . . . . .
        . . . . . 3 3 3 3 3 3 . . . . .
        . . . . . 3 3 3 3 3 3 . . . . .
        . . . . . 3 3 3 3 3 3 . . . . .
        . . . . . 3 3 3 3 3 3 . . . . .
        . . . . . 3 3 3 3 3 3 . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        """),
    SpriteKind.player)
mySprite2 = sprites.create(img("""
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . 5 5 5 5 5 5 . . . . .
        . . . . . 5 3 3 3 3 5 . . . . .
        . . . . . 5 3 3 3 3 5 . . . . .
        . . . . . 5 3 3 3 3 5 . . . . .
        . . . . . 5 3 3 3 3 5 . . . . .
        . . . . . 5 5 5 5 5 5 . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        """),
    SpriteKind.food)
mySprite2.set_position(132, 30)
mySprite.set_position(84, 60)
list2 = [mySprite]
delay = 200
info.set_score(0)

def on_on_update():
    index = 0
    while index <= len(list2) - 1:
        if index < len(list2) - 1:
            list2[len(list2) - (index + 1)].x = list2[len(list2) - (index + 2)].x
            list2[len(list2) - (index + 1)].y = list2[len(list2) - (index + 2)].y
        index += 1
    if dir2 == 0:
        mySprite.x += 6
    elif dir2 == 1:
        mySprite.x += -6
    elif dir2 == 2:
        mySprite.y += 6
    else:
        mySprite.y += -6
    if mySprite.x > 160:
        mySprite.x = 0
    elif mySprite.x < 0:
        mySprite.x = 156
    if mySprite.y > 120:
        mySprite.y = 0
    elif mySprite.y < 0:
        mySprite.y = 120
    pause(delay)
game.on_update(on_on_update)

def on_on_update2():
    global dir2, lastDir
    if controller.up.is_pressed():
        if lastDir != 2:
            dir2 = 3
    elif controller.down.is_pressed():
        if lastDir != 3:
            dir2 = 2
    elif controller.right.is_pressed():
        if lastDir != 1:
            dir2 = 0
    elif controller.left.is_pressed():
        if lastDir != 0:
            dir2 = 1
    lastDir = dir2
game.on_update(on_on_update2)

def on_update_interval():
    global delay
    if delay > 50:
        delay += -10
game.on_update_interval(5000, on_update_interval)
