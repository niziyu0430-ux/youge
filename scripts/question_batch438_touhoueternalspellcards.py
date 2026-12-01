"""东方永恒符卡 Steam Windows 正式版逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ETERNALSPELLCARDS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Steam 简中发行商商店",
           "https://store.steampowered.com/app/1464170/Touhou_Eternal_Spell_Cards/?l=schinese",
           "东方玄域、简中 Windows 单人本体；灵梦调查黑影，神社、森林与湖泊场景。",
           "Steam App 1464170"),
    source("MENU", "发行商主界面实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1464170/ss_01656546fe61d7a49da13bdc0d15190a5ab9ce39.1920x1080.jpg?t=1727019375",
           "主菜单有开始、选项与退出；画面有满月、红叶、远屋和灵梦。",
           "Steam App 1464170 主界面"),
    source("ROOM", "发行商普通房间实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1464170/ss_353bf1c5cd6d118693c82b44cf5bbbe70e7a666c.1920x1080.jpg?t=1727019375",
           "第二关石径与草地、顶端任务进度、白色传送门、齿轮和灵梦头像旁的生命/能量；宝箱给可领取或取消的三张奖励卡，图示基础符札伤害与蓝量回复。",
           "Steam App 1464170 第二关截图"),
    source("PATCH", "东方玄域官方 Steam 更新 2.8 与 2.9",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1464170&count=20&maxlength=0&feeds=steam_community_announcements",
           "2.8 增加首领奖励；2.9 增加实时生命/能量数值及命中特效。",
           "Steam App 1464170 正式版 2.8 / 2.9"),
    source("BOOKS", "发行商帕秋莉实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1464170/ss_fcffa086c96afa324990340203e33a4c532030be.1920x1080.jpg?t=1727019375",
           "房顶紫树、深色石地、首领血条、帕秋莉和绕成曲线的蓝色书本；可沿不同空地移动。",
           "Steam App 1464170 第六关截图"),
    source("PLAY", "同 App 简中 Steam 玩家报告",
           "https://store.steampowered.com/app/1464170/_/?curator_clanid=34823631&l=schinese#app_reviews_hash",
           "White_Dawn 核对结算宝箱三项与帕秋莉；Ez4all 核对鼠标控制的普通红符、环形符卡、掉落与生命或蓝量上限；冷笑黑妖核对第一关、草边可过、传送门、齿轮和取消奖励。",
           "Steam App 1464170 正式版普通玩法", "firsthand"),
]


GROUPS = [
    ("start", "开场把时间花在哪一步", [
        ("moonmenu", "月亮下是开始和选项。你先点哪边？",
         [("直接开始，玩一间再说", "w"), ("先看看选项页", "p")], "MENU"),
        ("firstroom", "进第一关，你先试哪件事？",
         [("在草地边走一圈", "w"), ("试试红符朝哪边飞", "t")], "PLAY"),
        ("shadowintro", "开场提到黑影。你想怎么接着玩？",
         [("把灵梦的对话看完", "s"), ("先进房间，看看这局怎么玩", "q")], "STORE"),
    ]),
    ("chest", "从数项随机升级中做取舍", [
        ("bluepicks", "第二关宝箱刷出回蓝和加红符伤害。你拿哪种？",
         [("先拿回蓝，符卡能常用", "b"), ("先加红符，看平时的手感", "t")], "ROOM"),
        ("hpmp", "宝箱同时有生命上限和蓝量上限。你选哪个？",
         [("加生命，多留一点余地", "g"), ("加蓝量，留给符卡", "b")], "PLAY"),
        ("chestcancel", "三张宝箱卡都用不上。你点领取还是取消？",
         [("挑一张能立刻用的", "f"), ("取消，直接往下一间走", "q")], "ROOM"),
    ]),
    ("portal", "传送门出现后决定何时离开", [
        ("pickup", "白门开了，脚边还掉着一团蓝。你怎么走？",
         [("先捡蓝再过门", "c"), ("马上过门", "q")], "PLAY"),
        ("progressbar", "顶端写着任务完成，画面上还留着弹幕。你往哪看？",
         [("找白门的位置", "navigation_information_review"), ("先看当前这片空地", "p")], "ROOM"),
        ("stoneorgrass", "看见下一关的白门了。你从哪边过去？",
         [("顺石板路走过去", "p"), ("绕草边走，顺路看看这一侧", "w")], "ROOM"),
    ]),
    ("readscreen", "读懂房间里不同的状态提示", [
        ("redblue", "画面开始显示红蓝数值。两条都变化时，你先看哪一条？",
         [("看红条，决定这局打多急", "g"), ("看蓝条，安排下一次符卡", "b")], "PATCH"),
        ("toporhero", "刚进一间新房，你第一眼看哪里？",
         [("看上面这关要做什么", "q"), ("看头像旁的红蓝，知道手头还有多少", "management_status_review")], "ROOM"),
        ("gearopen", "刚到第二关，右上角有个齿轮。你会怎么做？",
         [("开齿轮看看都有什么", "p"), ("先试试石径和草地那一带", "w")], "ROOM"),
    ]),
    ("spells", "主动体验普通符札和范围符卡", [
        ("redorring", "蓝还够放一圈符卡。你怎么用？",
         [("现在放一圈，看看范围", "i"), ("继续用红符，把蓝留给下一间", "b")], "PLAY"),
        ("circlebook", "帕秋莉的蓝书绕出来了。你更想看什么？",
         [("书本的路线，找块舒服的位置", "p"), ("自己的符卡动画，看看两种图案碰在一起", "a")], "BOOKS"),
        ("moveandaim", "刚学会用鼠标放红符。你还想试哪种手感？",
         [("沿草地走，看看移动时能不能跟上", "t"), ("停一停，试向两个方向放符", "i")], "PLAY"),
    ]),
    ("settingpace", "决定什么时候调整游戏节奏", [
        ("titleagain", "上一局刚打过开头，回到菜单。现在做什么？",
         [("再开一局，把第一关走顺", "t"), ("先翻选项，再决定还玩不玩", "p")], "MENU"),
        ("earlygreen", "上一段忙着看红蓝条，没留意早期草地。接下来呢？",
         [("下一间先找开阔的地方，看清地图", "w"), ("适应这套数值提示，继续按原来的节奏走", "f")], "ROOM"),
        ("newfightvfx", "更新多了受击闪光。刚进普通房，你想先留意什么？",
         [("看几次闪光，认出判定反馈", "f"), ("盯着灵梦的位置，照以前的方式走", "t")], "PATCH"),
    ]),
    ("stories", "给剧情或场景留多少时间", [
        ("youkaistart", "故事说黑影搅动了人和妖怪。你更想先弄明白什么？",
         [("灵梦为什么要管这件事", "r"), ("黑影是在什么地方出现的", "navigation_information_review")], "STORE"),
        ("shadowvisit", "灵梦开始查黑影，眼前是林子。你把注意力放在哪？",
         [("继续跟她的调查往下看", "s"), ("多看看林子里的路和布景", "w")], "STORE"),
        ("grasstalk", "房间前还有一段带草纹的对话。你会停多久？",
         [("等台词读完再继续", "s"), ("看清自己要去哪就继续", "q")], "PLAY"),
    ]),
    ("nexttry", "给下个房间或下一局定一个目标", [
        ("bossreward", "首领结束后看到奖励。你先做什么？",
         [("看明白这次奖励添了什么", "c"), ("确认还有没有下一段，接着玩", "q")], "PATCH"),
        ("differentdraw", "再开一局，你想怎么用宝箱？",
         [("还是留意上次顺手的属性", "t"), ("碰到没用过的属性就拿来试", "i")], "PLAY"),
        ("secondlook", "早期石径上看不清普通红符。你接下来怎么试？",
         [("换到背景干净的地方看一轮", "p"), ("走到草地上继续，照自己的节奏放符", "pace_flexible")], "ROOM"),
    ]),
    ("lookbackart", "回想最醒目的美术细节", [
        ("moonmemory", "想起开始画面，你更记得哪一块？",
         [("月亮和树影", "a"), ("走进画面里的灵梦", "r")], "MENU"),
        ("forestmemory", "回想早期森林，你印象更深的是？",
         [("铺到草地里的石径", "w"), ("画面突然亮起的白门", "f")], "ROOM"),
        ("bookmemory", "想起帕秋莉的房间，什么先浮现在你脑子里？",
         [("蓝书摆出的曲线", "a"), ("紫树下那片深色石地", "w")], "BOOKS"),
    ]),
    ("lookbackgain", "回顾奖励里最期待的结果", [
        ("gaincard", "宝箱三张卡亮出来时，什么最容易让你高兴？",
         [("终于刷到正想要的那条属性", "c"), ("刷到一条没玩过的，正好试试", "i")], "ROOM"),
        ("turnblue", "这一局红符照常，但回蓝变快。有什么变化你最在意？",
         [("放整圈符卡的机会多了", "b"), ("自己越来越摸准有蓝和没蓝的节奏", "t")], "PLAY"),
        ("bossend", "回想打过首领之后，你更期待哪一刻？",
         [("看见结算给的东西", "c"), ("知道下一段调查会去哪", "s")], "PATCH"),
    ]),
    ("lookbackstory", "回想故事线索如何牵住注意力", [
        ("shadowmemory", "回想开场，黑影最勾住你的是什么？",
         [("灵梦会怎么问出原委", "r"), ("后面还能逛到哪些地方", "w")], "STORE"),
        ("shrinehistory", "听说有废弃神社和森林，你最想记下什么？",
         [("这些地点各自是什么样", "w"), ("沿途遇见的人和妖怪说了什么", "s")], "STORE"),
        ("firstrepeat", "第一次从普通房间走进传送门，你更惦记什么？",
         [("后边还有谁登场", "s"), ("下一间会不会换一批新东西", "w")], "PLAY"),
    ]),
    ("lookbackreason", "回顾哪些感受值得继续玩", [
        ("clearedmemory", "顶端任务显示完成时，什么更有劲？",
         [("自己刚才移动得挺顺", "t"), ("终于可以跨过白门了", "q")], "ROOM"),
        ("numbersmemory", "红蓝数值出现后，哪点让你更乐意往下玩？",
         [("受击和恢复都容易看懂", "f"), ("这局到底要带哪种属性变得好选", "b")], "PATCH"),
        ("papermemory", "回想第一次用出整圈符卡，你记住了什么？",
         [("红符散开的样子", "a"), ("自己在一间陌生房试出了它的用法", "i")], "PLAY"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ETERNALSPELLCARDSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ETERNALSPELLCARDS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅核对 Steam App 1464170 本体，排除独立试玩及其他东方玄域作品。房间和升级选项以游戏实际刷出为条件，不依赖存档、网络或榜单。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="touhoueternalspellcardssteam", title="东方永恒符卡", game_ids=["steam-1464170"],
    scope="东方玄域开发的单人正式本体，采用简中；以开场、早期房间、随机奖励、黑影和帕秋莉画面为范围。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "八个题位选择具体行动，四个题位回想本人记得的场景。",
        "后期帕秋莉与首领奖励均有开场、早期普通房间或主界面替换。",
    ],
    modes=[dict(id='default', label="东方永恒符卡 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
