"""Dedicated scenes for DigitalZeon's Last Night of Winter on Windows.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'LASTNIGHTOFWINTER_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "Steam 简中本体与系统说明",
           "https://store.steampowered.com/app/1651610/Last_Night_of_Winter/?l=schinese",
           "2022-08-09 Windows 单机简中，古堡地牢、外围和高塔三段旅途，寻找继承者，非线性探索与三档难度",
           "1651610 正式本体非独立试用"),
    source("ACH", "同 App 的 Steam 官方成就",
           "https://steamcommunity.com/achievements/1651610",
           "水瓶、铁匠强化、与狗猫互动、拒绝侍者与困难通关、收集四份矿石",
           "以本体成绩和可检验动作确认游戏内容"),
    source("DEVTALK", "DigitalZeon 在 Steam 的地牢实机关卡答复",
           "https://steamcommunity.com/app/1651610/discussions/0/3061869473065647400/",
           "地牢钥匙，关在牢房的可对话同伴、给水，地牢喷泉房。同类牢房场景见正式商店图",
           "原开发者描述开场关卡，交叉使用正式牢房截图。不采用试玩难度或数值"),
    source("PLAYER", "同 App 已发行的玩家实玩记录",
           "https://store.steampowered.com/app/1651610/Last_Night_of_Winter/?curator_clanid=27162873&l=english#app_reviews_hash",
           "发行后实玩者记录倒下回喷泉、捷径、可用游戏金币强化，水瓶能回复的界面，其中成就可在 Steam 查",
           "只引用正式本体玩家第一手所见，不假定后续版本传闻", "firsthand"),
    source("PLAY", "正式发行后完整困难游玩",
           "https://www.youtube.com/watch?v=dvc_iccFtWs",
           "地牢 0:00，矿石 1:16:52／1:44:33／1:48:54／2:06:01，侍者 1:18:40，猫 1:21:16，花园 1:33:07，图书馆 2:00:25。装备、宝石和强化可见",
           "关卡时间码与同 App 成就互证。不采用平台限定菜单", "firsthand"),
    source("STONE", "地牢火把和状态画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1651610/ss_03f383652bcdaa50c0e40fb1a3eae2fd9fac5def.1920x1080.jpg?t=1711558859",
           "石室火把和生长的根系，左上角色状态、右下水瓶与金币位",
           "Steam Windows 同 App 商店实机图，按可见地形、对话、人物和界面核对"),
    source("WELL", "林边红顶井画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1651610/ss_11a9e90d618027dfdca31c68e7ec60f995103b3e.1920x1080.jpg?t=1711558859",
           "井、路灯、门、墓碑和积水，画面上的道具与水瓶栏",
           "Steam Windows 同 App 商店实机图，按可见地形、对话、人物和界面核对"),
    source("ASK", "斗篷人的书架对话",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1651610/ss_a7d80b5081ca8956c49fe71eb29a3823229ebc7a.1920x1080.jpg?t=1711558859",
           "斗篷人问是什么让主角坚持，书架和台灯柜台",
           "Steam Windows 同 App 商店实机图，按可见地形、对话、人物和界面核对"),
    source("CELL", "开场牢房的中文对话",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1651610/ss_c00dceaad2339047d04f6a9628965075aa0d7ad2.1920x1080.jpg?t=1711558859",
           "铁栏和箱子旁有角色，提起今夜是唯一机会",
           "Steam Windows 同 App 商店实机图，按可见地形、对话、人物和界面核对"),
    source("IRON", "红顶屋旁铁匠的画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1651610/ss_721fa59f3a45b137e59b0b695d3ec8516536d06c.1920x1080.jpg?t=1711558859",
           "锻台、炭火、木桶与红绿屋顶，角色可到锻台",
           "Steam Windows 同 App 商店实机图，按可见地形、对话、人物和界面核对"),
    source("FROG", "林中浅水和青蛙",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1651610/ss_4658275a64bd9c1008c3c00525ac39789b0133e4.1920x1080.jpg?t=1711558859",
           "池水边的像素青蛙、草木、左上装备图标和右下道具栏",
           "Steam Windows 同 App 商店实机图，按可见地形、对话、人物和界面核对"),
    source("CHAIN", "链封石门画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1651610/ss_77ddc11d972c79fdada5caf3255e03485d35da55.1920x1080.jpg?t=1711558859",
           "石门上多道链条，红色悬挂场景、墙根和雕刻",
           "Steam Windows 同 App 商店实机图，按可见地形、对话、人物和界面核对"),
    source("HUB", "Steam 本体社区中发行后亲历条目",
           "https://steamcommunity.com/app/1651610",
           "发行后玩家描述过单独的岔路、会下沉的池内木板、柜子与铁匠矿石收集",
           "仅用明确的玩家现场陈述并与同 App 场景来源对照", "firsthand"),
]


GROUPS = [
    ("从地牢找路", "对出路线索与路边岔口作取舍", [
        ("第一次出牢间", "牢房出来，火把照着石走廊。你先怎么走？",
         [("沿走廊找出口", "q"), ("把边上的小房间看一遍", "w")], "CELL"),
        ("石门上的重链", "遇上缠满锁链的石门，眼下过不去。你怎么办？",
         [("记下位置，拿到新本领再来", "p"), ("继续走还没看的路线", "w")], "CHAIN"),
        ("堡垒外的两条路", "出了地牢，眼前有能去的岔路，也能往高塔方向走。你先去哪？",
         [("走一段岔路，看看能碰到什么", "w"), ("按找继承者的目标往前", "q")], "BASE"),
    ]),
    ("铁栏后的人", "在地牢选择关注角色还是加快探索", [
        ("头一回听见牢中人", "牢里的人说今晚是唯一机会。你接下来会？",
         [("继续听听他想做什么", "s"), ("先到旁边的房间找出口", "q")], "CELL"),
        ("关起来的帮手", "拿到地牢钥匙后，牢里的人还在等。你会？",
         [("回去开牢门，看看他需要什么", "s"), ("先看看钥匙还能开哪些路", "w")], "DEVTALK"),
        ("可递出的水", "遇到牢中缺水的角色，自己的瓶子也带着水。你怎么选？",
         [("把水给他，看看他后面会怎么做", "s"), ("先留着水，继续找路", "management_status_review")], "DEVTALK"),
    ]),
    ("水瓶和补给", "围绕游戏内瓶位、恢复和回头选择", [
        ("水瓶补给", "刚喝过水，喷泉房没走远。你还会回去吗？",
         [("回喷泉把状态补好", "management_status_review"), ("继续走还没探开的那一段", "w")], "PLAYER"),
        ("第一次喝水", "地牢里第一次要用水瓶，你宁愿什么时候喝？",
         [("刚掉些状态就补，稳稳往前", "management_status_review"), ("等真的快撑不住，再用这次机会", "t")], "ACH"),
        ("侍者递出水", "遇到端水的侍者，你包里也有自己的水。怎么回？",
         [("接受，看看这段对话接下来怎么走", "s"), ("谢绝他，继续带自己的水", "r")], "PLAY"),
    ]),
    ("回头的路", "以已经走过和即将开放的路做具体选择", [
        ("从喷泉再出发", "倒下回到喷泉后，两条路里一条刚找到捷径。怎么走？",
         [("走捷径，回到刚才的位置", "navigation_information_review"), ("走旧路，顺手看刚漏掉的房间", "w")], "PLAYER"),
        ("新道具到手", "有个新道具能让你去之前够不到的地方。你先去哪儿？",
         [("回到记得的那个堵点试试", "p"), ("继续朝前，看看先会推开什么", "w")], "BASE"),
        ("墓地边的红顶井", "走到挂灯和红顶井旁，你注意到旁边还有一圈墓碑。先去哪边？",
         [("顺着灯和路往前", "q"), ("多去看一眼井和墓碑边", "w")], "WELL"),
    ]),
    ("路上的可选事", "在环境气氛和推进目标间取舍", [
        ("见到小狗", "堡垒里碰到能互动的小狗，下一段路也找到了。你会？",
         [("停下来摸摸它", "h"), ("先沿找到的路走下去", "q")], "ACH"),
        ("想再找那只猫", "碰见过一次猫，附近还能继续探。你现在会？",
         [("留一会儿，想找到它并摸一摸", "h"), ("先去没去过的屋子", "w")], "ACH"),
        ("屋里的柜子", "古堡房里有可以打开的柜子，也有通往别处的门。你会先？",
         [("把眼前柜子打开看看", "c"), ("先过门，看下一间是什么", "w")], "HUB"),
    ]),
    ("强化和收集", "把有限的游戏时间给路线或成长", [
        ("第一次到锻台", "到铁匠那里，金币够做一次强化了。你怎么选？",
         [("当场升一次，再出发", "g"), ("先留着，等摸清想练的方向", "management_status_review")], "ACH"),
        ("四份矿石", "铁匠的矿还差一份，前面还有新的区域。你会？",
         [("回去找一圈，想凑齐交给他", "c"), ("继续开新区域，碰上了再交", "w")], "ACH"),
        ("地牢金币", "地牢地上还有几枚游戏金币，出口就在视线里。你会？",
         [("回身捡完，留给以后的强化", "g"), ("先去出口，金币随路遇见再捡", "q")], "PLAYER"),
    ]),
    ("给自己选挑战", "按不同情境决定练习、难度和节奏", [
        ("第一次选难度", "开新档，三档难度摆在面前。你想怎么过这一夜？",
         [("挑轻松些的，好好走完故事", "s"), ("挑严一点的，慢慢把手感练出来", "t")], "BASE"),
        ("反复回到喷泉", "又从喷泉醒来，就差一段能过去。你接下来去哪？",
         [("回刚才那段，再练一轮", "t"), ("先去旁边开另一段路", "w")], "PLAYER"),
        ("要做困难全程成就", "已经走通普通难度，知道困难成就要从头算。要开新档吗？",
         [("单开一个困难档，试着从头走完", "k"), ("保留现有难度，再看自己漏掉了哪里", "w")], "ACH"),
    ]),
    ("探索方向", "在不同区域和现有路线之间定下次目标", [
        ("林里遇见青蛙", "走进有大青蛙的水洼边，你有时间顺手探一处。你会？",
         [("沿着水走，看林里还藏了什么", "w"), ("回到原来的路，接着往堡垒里走", "q")], "FROG"),
        ("沉木板旁", "见到池子里的木板会下沉，你会在这里停多久？",
         [("多试两回，把这段的节奏弄清", "t"), ("先退回岔口，试试没走的那边", "w")], "HUB"),
        ("初进图书馆", "走到图书馆，今晚还有空看一处。你会？",
         [("先看看图书馆还有哪些区域", "w"), ("回头把刚才没看完的路补上", "c")], "PLAY"),
    ]),
    ("这一夜的故事", "回想推动自己探索的剧情动力", [
        ("再睁眼的时候", "主角从死亡中醒来，只记得这趟的目的。哪点让你继续玩？",
         [("想知道他为什么非找继承者不可", "s"), ("想亲手带这个人走出地牢", "r")], "BASE"),
        ("铁栏旁那句话", "牢里的人提到今晚是唯一机会。回想这段，你最想知道？",
         [("他说的机会究竟指什么", "p"), ("他自己当时有多着急", "s")], "CELL"),
        ("书架后那个人", "斗篷人问主角为什么还在坚持。过后你还在想什么？",
         [("我会给主角一个怎样的回答", "r"), ("这位斗篷人为什么问这个", "s")], "ASK"),
    ]),
    ("沿途画面", "回想不同像素场景的氛围与路线", [
        ("火把和石砖", "回想开场的地牢，哪样你更容易在脑里画出来？",
         [("火把边爬上墙的根须", "a"), ("出牢房后转进走廊的方向", "navigation_information_review")], "STONE"),
        ("墓地的灯", "想起红顶井旁的墓地，哪一点最让你记得这个地方？",
         [("夜里那点暖黄的灯光", "a"), ("井、门和水洼一起让我想绕过去看看", "w")], "WELL"),
        ("铁匠的街角", "到过铁匠那一带后，你记住的是？",
         [("红绿屋顶下面那团炉火", "a"), ("在那里找到可以强化的地方", "g")], "IRON"),
    ]),
    ("自己的进展", "回忆过关时真正想重复的体验", [
        ("终于走出地牢", "回想第一次成功走出地牢，你因为什么最高兴？",
         [("终于见到城堡外面是什么样", "w"), ("我把老走错的那段路记熟了", "t")], "BASE"),
        ("打开回去的捷径", "发现一条能更快回喷泉的捷径，你为什么会记住它？",
         [("总算把两段熟悉的路接起来了", "p"), ("以后能少重走一大截", "navigation_information_review")], "PLAYER"),
        ("第一个有用的新本领", "想到第一次靠新本领进了原本到不了的地方，你喜欢哪一刻？",
         [("突然想通原来那条路这么用", "p"), ("亲眼看到挡路后面是个新地方", "w")], "BASE"),
    ]),
    ("结束后还想做什么", "回顾探索、支线和回访的留恋", [
        ("重开也愿意走地牢", "地牢开头如果再玩一遍，你最想做什么？",
         [("去听听第一回没细听的角色", "s"), ("把每个岔口都多探一遍", "w")], "CELL"),
        ("再见到猫以后", "想起那只最后可以摸到的猫，你会为什么再开游戏？",
         [("想顺路看看它，歇一会儿", "h"), ("想补完这一类常错过的小事", "c")], "ACH"),
        ("最后的高塔", "接近高塔时，哪种想法更能解释你为什么走到这里？",
         [("我要知道继承者和诅咒的结局", "s"), ("我想看看这座塔顶的世界", "w")], "BASE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'LASTNIGHTOFWINTERS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'LASTNIGHTOFWINTER_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅谈已见的地牢、堡垒外围、铁匠、林间、图书馆和高塔、游戏道具与选择。未走到相应区域的题目可换为开场或普通探索。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="lastnightofwintersteam", title="无尽长夜", game_ids=["steam-1651610"],
    scope="DigitalZeon 于 2022 年 8 月在 Steam 推出的原生 Windows 单人本体，含官方简中界面和字幕。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "英文原名 Last Night of Winter。按 Steam 简中确切标题，无尽长夜不是《守夜人：长夜》。",
        "主语始终为游戏角色和游戏内行为。成就仅用于核准可交互内容，不以达成为答题门槛。",
    ],
    modes=[dict(id='default', label="无尽长夜 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
