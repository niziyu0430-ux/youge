"""Demon Hunter, MoonlightGames' renewed Steam Windows build.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DEMONHUNTERMOONLIGHT_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("CN", "MoonlightGames Steam 简中正式本体",
           "https://store.steampowered.com/app/2478750/_/?l=schinese",
           "Windows、简中、银湖村前情，野外和地城升级、属性、技能、图纸制作与强化。",
           "正式单人游戏，取 Renewal 后的当前商品说明"),
    source("PLAY", "MoonlightGames 正式英文产品及两个更新后的实机展示",
           "https://store.steampowered.com/app/2478750/Demon_Hunter/",
           "Silver Lake Village 和养成流程；展示道具、人物、两个区域和地图界面。",
           "该 App 新版本的官方实机与说明"),
    source("VERSION", "MoonlightGames 公开 Steam 更新记录",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2478750&count=10&maxlength=0",
           "2025 年 12 月 16/17 日两条 Renewal，20 日修正。",
           "仅用于确认版本边界，不把旧版机制用于当前题"),
    source("LAVA", "正式 PC 截图·岩浆桥",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2478750/db7912a4a2c070ae1b0c94e2976e9bf34ba801ec/ss_db7912a4a2c070ae1b0c94e2976e9bf34ba801ec.1920x1080.jpg?t=1766396933",
           "道路两侧橙色熔岩、架起的桥和台阶、左侧任务进度与底部状态。",
           "MoonlightGames 同一 App 2025 年更新后的 Steam 正式游戏图"),
    source("WINGS", "正式 PC 截图·方形石台",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2478750/4f0efbab12a511f34dc46a28aaf74105f077c7d7/ss_4f0efbab12a511f34dc46a28aaf74105f077c7d7.1920x1080.jpg?t=1766396933",
           "石砖、岩浆边和浅色翼怪，任务条位于左侧而技能栏在下。",
           "MoonlightGames 同一 App 2025 年更新后的 Steam 正式游戏图"),
    source("BLUE", "正式 PC 截图·蓝色石桥",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2478750/0295005f8235968e3d6bd06997cb221536c3dd95/ss_0295005f8235968e3d6bd06997cb221536c3dd95.1920x1080.jpg?t=1766396933",
           "铺方砖的高处桥面、蓝底雾、底部图标与红蓝两个状态球。",
           "MoonlightGames 同一 App 2025 年更新后的 Steam 正式游戏图"),
    source("ARC", "正式 PC 截图·里层蓝石房",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2478750/130d0ac9fcdcf4d897e0a9cd5e1672ba9298e2e4/ss_130d0ac9fcdcf4d897e0a9cd5e1672ba9298e2e4.1920x1080.jpg?t=1766396933",
           "地砖纹路、紫蓝色虚构技能和小数字、HUD 冷却数字。",
           "MoonlightGames 同一 App 2025 年更新后的 Steam 正式游戏图"),
    source("SHOP", "正式 PC 截图·市集补给",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2478750/040a6c47c28e1a49e89ba2c84e600359097161dc/ss_040a6c47c28e1a49e89ba2c84e600359097161dc.1920x1080.jpg?t=1766396933",
           "世界画面左栏商店，强化卷及红、蓝、绿药水列有游戏内金币价格。",
           "MoonlightGames 同一 App 2025 年更新后的 Steam 正式游戏图"),
    source("GEAR", "正式 PC 截图·角色与背包",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2478750/a73cc3e5dd282975e93505710436a43be581b4e1/ss_a73cc3e5dd282975e93505710436a43be581b4e1.1920x1080.jpg?t=1766396933",
           "左为属性，中心人物和穿戴，中右为装备栏和背包，列出力量、敏捷和智慧。",
           "MoonlightGames 同一 App 2025 年更新后的 Steam 正式游戏图"),
    source("FIELD", "正式 PC 截图·Fenrir 的草地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2478750/e03a2b38851a7c5bc32c787ddf914a6026ea4cdf/ss_e03a2b38851a7c5bc32c787ddf914a6026ea4cdf.1920x1080.jpg?t=1766396933",
           "野外绿地、带紫光的游戏效果、上方名为 Fenrir 及右上小地图。",
           "MoonlightGames 同一 App 2025 年更新后的 Steam 正式游戏图"),
    source("GOLEM", "正式 PC 截图·Rock Golem 的灰地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2478750/bbb1d994e7abedfbebabe371abd5eb8667c2275a/ss_bbb1d994e7abedfbebabe371abd5eb8667c2275a.1920x1080.jpg?t=1766396933",
           "灰土色野外、石怪体型、上方名为 Rock Golem 和右上的小地图。",
           "MoonlightGames 同一 App 2025 年更新后的 Steam 正式游戏图"),
]


GROUPS = [
    ("成长这一次先做什么", "首次升级时在可操作界面内选择", [
        ("先开哪个面板", "画面提示升级了，你先做哪一件？",
         [("打开角色页，把手里的属性点分一分", "g"), ("先看能不能学新技能，想留个新图标", "i")], "CN"),
        ("力敏智三个数", "点数够加一项，力量和智慧你更想先试哪个？",
         [("先点力量，想看看角色面板的变化", "g"), ("先点智慧，想试试不同的成长方向", "i")], "GEAR"),
        ("熟练还是新鲜", "又到升级，这次你想用时间做什么？",
         [("看看常用技能的数值，再决定后面怎么养", "navigation_information_review"), ("学个新技能，想试新的游戏效果", "i")], "PLAY"),
    ]),
    ("这点材料怎么放", "分配虚构掉落材料与装备的时间", [
        ("新图纸", "新装备图纸掉出来了，一时只能做一件。你现在怎么选？",
         [("照图纸做一件，想试它装到角色身上是什么样", "b"), ("留着材料，等有更想做的装备", "management_status_review")], "CN"),
        ("做出来能强化", "刚做出一件新装，你想先怎么试？",
         [("先穿着走一段，弄清它和旧装有什么不同", "f"), ("去做一次强化，看它还能升到哪", "g")], "PLAY"),
        ("强化一件还是换装", "手里的材料能留给下件新装，也能强化旧装。你先做哪边？",
         [("强化现在常穿的，想看它能走多远", "g"), ("把材料攒起来，给还没做过的装备", "b")], "CN"),
    ]),
    ("在市场怎么补", "按当前游戏内道具和金币决定", [
        ("强化卷或药水", "市集里卷轴和药水都能买，可金币只够一类。你选什么？",
         [("买强化卷，先照顾身上的装备", "b"), ("先补药水，接着走下一张图", "q")], "SHOP"),
        ("红蓝两个状态", "回补给商店时，红蓝药水都能买。你先补哪类？",
         [("先补红药，想把生命值留足", "pace_flexible"), ("先补蓝药，给常用技能留点余量", "management_status_review")], "SHOP"),
        ("正站在街边", "走到市集，看见摆摊的地方。你先做什么？",
         [("开商店看货，把出门前的东西备一备", "management_status_review"), ("先沿石路看看城里这片地方", "w")], "SHOP"),
    ]),
    ("房间和地图的顺序", "选择探索不同已证实的地形", [
        ("草地小地图", "进入绿地，右上小地图亮了。你先用它做什么？",
         [("确认自己在这片草地的哪里", "navigation_information_review"), ("先沿草地走，遇到岔路再看图", "w")], "FIELD"),
        ("蓝桥两头", "刚踏上雾里的蓝色石桥，你会怎么走？",
         [("先沿桥走一段，看看对面连到哪里", "w"), ("先在桥头停一下，看清当前状态再走", "management_status_review")], "BLUE"),
        ("回村还是看地城", "刚出一趟野外，要不要直接进地城？",
         [("先回去看看图纸和装备，再进地城", "b"), ("趁还想探路，继续去下一个地方", "w")], "CN"),
    ]),
    ("哪块界面先看一眼", "以可见面板的反馈做取舍", [
        ("灰地大块石怪", "灰地里看到 Rock Golem 的名字，你先看哪里？",
         [("看大石头的外形，想认清这只怪", "a"), ("看右上小地图，知道自己走到哪一片", "navigation_information_review")], "GOLEM"),
        ("热桥的进度字", "走在熔岩桥上，画面跳出新的进度。你先留意什么？",
         [("看左上的任务数字，看看还剩多少", "q"), ("先看桥下的岩浆和台阶，回头再查数字", "a")], "LAVA"),
        ("技能图标灰了", "蓝砖房里有个技能图标还灰着。你会怎么做？",
         [("看它还剩多久，想掌握这个节奏", "t"), ("先继续走一间，到时再看看图标", "w")], "ARC"),
    ]),
    ("整理哪样物品", "用当前装备或面板做可观察的选择", [
        ("背包里有旧装", "装备换下来，包里还放着旧的。你怎么安排？",
         [("把两套属性对一对，弄明白差在哪", "f"), ("先保留旧装，之后想再配一套不同的", "b")], "GEAR"),
        ("背包待整理", "背包里积了不少东西，你现在先干什么？",
         [("打开背包，把装备和材料看一遍", "management_status_review"), ("先继续扫下一间，看这片图还有什么", "w")], "GEAR"),
        ("亮色两件哪里看", "背包有两件颜色不同的装备，先用哪个面板？",
         [("先看两件的属性，想比较具体差别", "f"), ("先点到角色身上，看它换完是什么样", "a")], "GEAR"),
    ]),
    ("这次往里走还是回头", "安排此轮在城镇及地城的收尾", [
        ("带着图纸回去", "这一趟拾到图纸，眼前还有一间地城。你怎么选？",
         [("回去做装备，我想先看看成品长什么样", "b"), ("再进去看看，想把这段探索走完", "q")], "CN"),
        ("地城里看经验", "离下一次升级很近，你打算把余下时间花在哪？",
         [("留在熟悉的地图，把这次升级做出来", "k"), ("回营地看看手里的东西，下次再练", "management_status_review")], "PLAY"),
        ("岩浆过道的余兴", "走到熔岩通道末尾，你还想往下走吗？",
         [("看看下一处房间，还有好奇的地形", "w"), ("回到熟悉的地方，今天留在这儿就够了", "pace_flexible")], "LAVA"),
    ]),
    ("游戏提示应该听哪边", "处理画面信号与当下目标", [
        ("任务快到了", "左上任务进度就差一点，你会把这段怎么收？",
         [("再走一小会儿，想把眼前这项收掉", "q"), ("现在去整理角色和背包，不赶这项", "pace_flexible")], "WINGS"),
        ("地面掉了下一件图纸", "这一段刚开出材料和图纸，你先确认什么？",
         [("确认是哪张图纸，想知道能做点什么", "c"), ("先清点材料够不够已有的装备制作", "management_status_review")], "CN"),
        ("换上物品再试手感", "新装备已经穿好，你最想去哪试一次？",
         [("回熟悉的野外，看看和穿旧装时差多少", "f"), ("去还没到过的地城，想换个环境看看", "w")], "PLAY"),
    ]),
    ("哪处画面最好认", "回顾当前本体的地形与光线", [
        ("蓝桥薄雾", "那段蓝色石桥，你先想起哪部分？",
         [("蓝灰色砖和下面的雾", "a"), ("踏上去才知道这条路还可以接着走", "w")], "BLUE"),
        ("岩浆红和灰墙", "回想岩浆旁，你更愿留哪个画面？",
         [("石台和走廊在红光里的颜色", "a"), ("层层台阶后露出的路和房间", "w")], "LAVA"),
        ("野外明暗线", "回想石怪附近那片野外，你更记得什么？",
         [("大石怪和地上的各色光效", "a"), ("小地图上找不到名字、要自己跑过去的地带", "w")], "GOLEM"),
    ]),
    ("自己长成什么样", "回顾点数、角色与装备前后", [
        ("第一次看懂属性", "第一次进属性页时，哪部分让你想停一会儿？",
         [("生命、法力和其他数值可以逐项看", "navigation_information_review"), ("中间人物和两边装备摆满以后很好看", "a")], "GEAR"),
        ("第一件做好", "自己做好的第一件装，哪个感觉更好？",
         [("看到原来的图纸和材料变成了能穿的东西", "b"), ("终于能把常用的角色往前养一截", "g")], "CN"),
        ("用过的一个招式", "你还记得哪种关于技能的感觉？",
         [("试了几次才把亮起、变灰的节奏用熟", "t"), ("换上新技能以后，游戏画面多了一种颜色", "a")], "ARC"),
    ]),
    ("哪里适合再转一圈", "回顾地貌、场景和故事入口", [
        ("银湖村是什么", "想起银湖村的前情，你最愿意再看哪部分？",
         [("人们为什么搬到这里，后来会怎样", "s"), ("村子和外面的地城切换时那种感觉", "w")], "CN"),
        ("市集的买卖框", "想到游戏里的市集，你最记得什么？",
         [("伞、木桶和石板让这里看起来像有人生活", "h"), ("打开左边菜单，那些补给恰好都能找齐", "management_status_review")], "SHOP"),
        ("草地配色和怪物", "回想草地里 Fenrir 出现那段，你最愿意记住什么？",
         [("绿色底上突然亮起紫色的光", "a"), ("走进这片野外才见到之前没看过的怪", "w")], "FIELD"),
    ]),
    ("继续一轮的真实理由", "回顾探索、养成及个人挑战", [
        ("进一次新地城", "如果只留时间再开一次，你想为什么进地城？",
         [("想看下一处场景有什么没见过的地貌", "w"), ("想看看角色的装备等级还能长到哪", "g")], "PLAY"),
        ("背包里那一排", "结算掉落收进包以后，什么最像你愿意再玩的理由？",
         [("还有一些装备没收过，想把同类找到", "c"), ("身上的搭配还有空，想给那一栏换个想法", "b")], "GEAR"),
        ("地城过了回城", "回村整理完再开下一次，什么更让你期待？",
         [("检验刚强化的东西，看看面板确实变了多少", "f"), ("再走出去，把陌生房间往前多探一截", "w")], "CN"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DEMONHUNTERMOONLIGHTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DEMONHUNTERMOONLIGHT_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="同 App 于 2023 正式发行，2025 年 12 月开发者公告为 Renewal。题面只采用更新后商品及实装截图直接可证的规则和背景。旧版固定关数和灵魂碎片系统、其他同名游戏不纳入。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="demonhuntermoonlightsteam", title="恶魔猎手", game_ids=["steam-2478750"],
    scope="MoonlightGames 的 Steam 2478750 Windows 单人本体，采用 2025 年 12 月更新后银湖村、野外、地城与养成。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "商店日历在不同时区为 7 月 12 日或 13 日，均为同一 Steam App。简中正式标题《恶魔猎手》，搜索别名可用 Demon Hunter；仅指 MoonlightGames。",
    ],
    modes=[dict(id='default', label="恶魔猎手 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
