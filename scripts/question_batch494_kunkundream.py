"""坤梦惊魂 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'KUNDREAM_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《坤梦惊魂》正式本体简中页",
           "https://store.steampowered.com/app/2808570/KunKun_dream_Startles_the_Soul/?l=schinese",
           "AIKUN，Windows 本体，单人与 1–4 人合作、五张地图、走廊篮球声与鸡鸣、收集梦境道具解谜以及双结局。",
           "题仅用本体已公开环境；不承诺实时可连接，不采用 DLC。"),
    source("COOP", "蓝若羽《坤梦惊魂》正式本体多人实录",
           "https://www.bilibili.com/list/228803159?bvid=BV1wE421N74Z&oid=1655779383",
           "2024-06-25 四人联机实录，正片对应游戏名称、角色扮相、梦境合作经历与场景梗。",
           "仅证明过往有实际四人体验，不推断线上现时可用。", "firsthand"),
    source("NET", "AIKUN Steam 社区公告",
           "https://steamcommunity.com/app/2808570/allnews/",
           "2024-09-24 的多人联机说明佐证本体模式存在且连接体验可能受影响。",
           "不引用排障、网络绕行或尚未上线的预告。"),
    source("HALL", "官方画面：蓝斜纹白墙",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_c6144a707d5299624c743a96ab9d867890803473.1920x1080.jpg?t=1794075077",
           "灯照湿地、蓝斜纹白墙、左侧较暗的门洞与墙边。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
    source("TEAM", "官方画面：合作玩家与蓝墙",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_d2156a5433f6a88b922b35053d81625348673442.1920x1080.jpg?t=1794075077",
           "蓝斜纹白墙、站在一起的两人和移动的照明光斑。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
    source("MELON", "官方画面：西瓜摊",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_5ab31a0551f4e95b25e50e6b3cb1d0fd2de3491b.1920x1080.jpg?t=1794075077",
           "影院般的局部光线，一排排西瓜与果摊。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
    source("SOFA", "官方画面：红沙发和小桌",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_a479442d678b2430e6a476addbf1a77897048474.1920x1080.jpg?t=1794075077",
           "红沙发、中间有散落物件的桌子、梦境人物、暖光。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
    source("FOG", "官方画面：雾中门楼",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_2f6e46a6f68f50133836f18a2f9bdd55732a09f9.1920x1080.jpg?t=1794075077",
           "深雾、低矮建筑、红色成对灯光、能循路到门口。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
    source("SHOP", "官方画面：陈列架与促销牌",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_2f594d411e692f599e41e888ec56b2c96b8f572d.1920x1080.jpg?t=1794075077",
           "走道边一排带圆脸贴图的道具、自动机器与彩色促销立牌。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
    source("DESK", "官方画面：旧电脑桌和照片",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_5e00f63d6cdfa1d9c604fe079633060f8347f2a0.1920x1080.jpg?t=1794075077",
           "开着的笔记本、桌上若干照片、竖灯与墙上海报。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
    source("POST", "官方画面：成排图画和空格",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_7f32cfa543951024a059b4dde34234a3682dd3f0.1920x1080.jpg?t=1794075077",
           "挂着不同站姿的图画，旁有空框，玩家正在照亮墙面。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
    source("CHAIR", "官方画面：空椅房",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_49ba19d462f813eabef1b39ba378c4df24d5a672.1920x1080.jpg?t=1794075077",
           "暖灯下的方形房间、错开的椅子、墙上海报和地面纸片。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
    source("CLOCK", "官方画面：立钟和白色数字提示",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2808570/ss_90fd019f0e31b5b0d1ff73cb39e4de760d63e738.1920x1080.jpg?t=1794075077",
           "突出的圆表盘，上方小摆件，周围分布白色数字牌。",
           "AIKUN 上传至正式 Steam Windows 本体的场景图，只采用游戏环境和谜面外观。"),
]


GROUPS = [
    ("先从哪儿认路", "梦境亮处、声音与第一关现场注意", [
        ("蓝白那面墙", "走到湿地映着蓝白斜纹的地方，你先看哪？",
         [("多看一眼墙和地上反光", "a"), ("看看较暗的门边往哪走", "w")], "HALL"),
        ("听到拍球", "空走廊传来拍球声，你先留意什么？",
         [("听它从什么方向来", "w"), ("找眼前有什么能查的东西", "q")], "PC"),
        ("红灯雾门", "雾里那幢屋前亮着红灯，你会？",
         [("往门口走近看看", "w"), ("停一下看雾里还有什么", "a")], "FOG"),
    ]),
    ("梦里的物件", "引到各屋内可见道具和提示", [
        ("桌上照片", "旧电脑旁摆着几张照片，你先翻哪儿？",
         [("看看桌面的照片", "s"), ("看看电脑和灯旁还有什么", "w")], "DESK"),
        ("西瓜摊一角", "光圈照出一排西瓜，摊子边还有东西。",
         [("顺着摊位仔细看看", "w"), ("留意这个熟悉场面怎么摆进梦里", "r")], "MELON PC"),
        ("促销立牌", "看到货架旁的彩色促销牌，你会？",
         [("走近读几眼牌子", "s"), ("先认货架上排了哪些道具", "c")], "SHOP"),
    ]),
    ("图案谜面", "只问虚构排列与阅读，不提供谜题步骤或答案", [
        ("墙画旁的空格", "墙画旁都有空框，你先留意什么？",
         [("对照几幅画有哪些不同", "p"), ("看看四周还有哪些同类框", "w")], "POST"),
        ("大钟和数字", "你找到立钟，墙上还有白色数字。",
         [("先看大钟上的指针", "p"), ("看看数字牌分布在哪", "navigation_information_review")], "CLOCK"),
        ("椅子间的纸", "暖灯房椅子不少，地上有纸片。",
         [("先看看脚边的纸", "q"), ("看看整间屋子怎么摆", "a")], "CHAIR"),
    ]),
    ("同伴怎么搭话", "真实合作可选，保留不需联机的对得上题位", [
        ("照蓝墙", "一起进过蓝白墙那间，朋友正四处照。",
         [("跟他说我看见哪处了", "o"), ("我再看看他没照到的地方", "w")], "TEAM COOP"),
        ("图画一起对", "一人读墙画，一人看空框，你愿意做哪边？",
         [("念一遍画里的人怎么站", "o"), ("把空框和旁边几张画对一下", "p")], "POST PC"),
        ("一个人走的线", "单人进空椅房，想先从哪一头看？",
         [("从有座椅的一边挨着看", "navigation_information_review"), ("直奔墙上显眼的图画", "q")], "CHAIR PC"),
    ]),
    ("布景到底是什么", "从空间、物件、熟悉的反差里选接下来有意思的事", [
        ("一圈红沙发", "看见围着小桌的红沙发，你先看哪儿？",
         [("看看小桌上散着什么", "c"), ("看看暖灯打出的颜色", "a")], "SOFA"),
        ("海报眼熟", "旧电脑桌上方挂着眼熟的海报，你会？",
         [("认一认墙上用了哪种画法", "a"), ("继续看看桌上能给什么线索", "p")], "DESK"),
        ("雾中两盏灯", "屋边的红灯在雾里越走越清楚。",
         [("拿它当认路用的标记", "navigation_information_review"), ("想站着看一会儿这片雾", "a")], "FOG"),
    ]),
    ("先把眼前弄懂还是接着走", "用从普通梦境到可选终点的真实条件", [
        ("墙画看半懂", "墙上的图和空框你还没看懂。",
         [("留下再对照一遍", "p"), ("先去另一处换换思路", "w")], "POST"),
        ("桌上场景足够了", "沙发间小桌看了一圈，哪步更想做？",
         [("再看看有没落下一件小物", "c"), ("往其他梦境场景看看", "w")], "SOFA PC"),
        ("第一次走出梦", "如果已经看到一个结局，你接着想做？",
         [("从头再看看另一条故事路", "s"), ("先记住刚玩出来的那个结局", "game_recording")], "PC"),
    ]),
    ("声音在耳边", "本体音景能做不含恐怖情节细节的选择", [
        ("鸡叫听见了", "走廊有一声鸡叫，你更想怎么接着逛？",
         [("停半拍辨是哪里响的", "navigation_information_review"), ("赶紧找到下一个线索点", "q")], "PC"),
        ("球声与人声", "合作旧局里远处有球声，朋友有新发现。",
         [("先过去听朋友讲发现", "o"), ("先自己留意这儿的声响", "a")], "PC COOP"),
        ("蓝墙的声光", "走到蓝纹墙下面，脚边反出一点光。",
         [("留心周围声音有没有变", "navigation_information_review"), ("先看看灯下有什么能辨认的东西", "p")], "HALL PC"),
    ]),
    ("回合里接着干什么", "让道具、朋友和视觉场景都进可行动选项", [
        ("架子看一半", "架子上有好几排道具，没都看完。",
         [("把这排看全了再走", "c"), ("留到往回走时再看", "pace_flexible")], "SHOP"),
        ("同伴指给你看", "合作时朋友说墙画那边好像有东西。",
         [("过去一起确认那张画", "o"), ("让朋友说一下，我照着找别处", "p")], "POST COOP"),
        ("雾里刚进门", "从雾里刚见到建筑门脸，你下一步？",
         [("到近处把门口看清", "q"), ("转身看走过来那条路", "w")], "FOG"),
    ]),
    ("回想梦里反差", "真实美术和熟悉的梗带来的不同印象", [
        ("西瓜为什么显眼", "想起西瓜摊，你首先记住什么？",
         [("一个日常场面忽然出现在梦里", "r"), ("摊位只有一点光照在上面", "a")], "MELON PC"),
        ("红沙发回想", "回想那圈红沙发，你先想起哪样？",
         [("光线把红色衬得很亮", "a"), ("小桌像有人刚用过", "s")], "SOFA"),
        ("亮堂货架", "想起有促销牌那房，你最记得？",
         [("成排道具像真的货架", "a"), ("想凑近认出每个东西的心情", "c")], "SHOP"),
    ]),
    ("回想谜题怎么让你停", "区分线索成形、成长、同步注意", [
        ("钟前停留", "想起游戏里的大钟，哪个细节留得最清？",
         [("圆表盘突然从暗处显出来", "a"), ("白底数字散在钟周围", "p")], "CLOCK"),
        ("墙画像谁", "回顾那排墙画，你记得自己先注意？",
         [("画上那些熟悉的动作", "r"), ("图画和框之间的规律", "p")], "POST"),
        ("空椅布局", "椅子房那一幕，什么让你停了下来？",
         [("想看地上纸片有没有线索", "p"), ("屋里散着那么多空椅", "a")], "CHAIR"),
    ]),
    ("回想你跟别人怎么玩", "选已经共同或独自体验的具体片段", [
        ("照墙那一刻", "回想和朋友照过蓝白墙，你记得？",
         [("有人刚好和我想到一块", "o"), ("自己跟着光看到的新角落", "w")], "TEAM COOP"),
        ("没人说话那段", "回想独自走在湿地走廊时，你记得？",
         [("墙面静得只有灯光", "a"), ("把门在哪边认明白的感觉", "navigation_information_review")], "HALL"),
        ("把线索讲给朋友", "想起在联机里分享过的梦境线索，你喜欢？",
         [("朋友立刻接上我的发现", "o"), ("俩人一起才弄清一幅图", "p")], "POST COOP"),
    ]),
    ("回想还会讲哪一段", "用明确经历区分结局、道具与声音", [
        ("耳熟一瞬", "想起熟悉的旋律混进拍球声，你最喜欢？",
         [("刚听出来是什么梗", "r"), ("音景让整条走廊都变了味道", "a")], "PC"),
        ("睡醒了吗", "已经看到一种结局，它留下什么？",
         [("还想知道另一个会怎样", "s"), ("更记得一路收集到了什么", "c")], "PC"),
        ("桌上照片回看", "回想那个开着电脑的小房间，你记得哪样？",
         [("散着的照片让人想补完故事", "s"), ("一盏灯就照出了很强的轮廓", "a")], "DESK"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'KUNDREAMS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'KUNDREAM_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只讨论梦境里对画面、声音、谜题、同伴与故事的偏好，不根据玩家的作答判断其个性或身体反应。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="kunkundreamstartlesthesoulsteam", title="坤梦惊魂", game_ids=["steam-2808570"],
    scope="Steam Windows 正式本体的虚构梦境、单人环境谜题，以及玩家已经经历的 1–4 人合作；不含付费附加外观",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "AIKUN 原生 Windows 正式发售 2024-06-24，正式名《坤梦惊魂》，英文 KunKun dream Startles the Soul。与《坤车惊魂》《坤号出口》不同 App。",
        "官方列本体单人与 1–4 人合作。只用已经见过的组队经历作答，联机题各有单人情境可换；不承诺当下连接、区服或环境。",
        "道具、环境与画面名多依可见物件描述，不把非官方描述当关卡名；排除附加内容、跳吓暴力细节和现实人物评价。",
    ],
    modes=[dict(id='default', label="坤梦惊魂 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
