"""寂灭扳机的 Steam Windows 1.0 本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'TRSL_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Steam 简中店铺 · 寂灭扳机完整本体",
           "https://store.steampowered.com/app/4200130/Trigger_of_Silence/?l=schinese",
           "Windows、2026 年发行、2040 年实验室、发光人形、实验室调查、波次与巢穴；区分独立试玩。",
           "只用虚构场景、人物动机、进度和界面，省略打斗行为。"),
    source("menu", "v1.0 PC 首轮实录 · 主菜单与说明",
           "https://www.bilibili.com/video/BV1s9L564Ewi/?t=0",
           "0–1 秒主界面有开始、设置、说明、退出及怪物背景；14–18 秒展开双语说明页。",
           "实录标题的试玩是视频栏目名，页面连至 App 4200130 且录像显示 v1.0。题面只问是否打开说明，不转录按键细节。", "firsthand"),
    source("settings", "v1.0 PC 实录 · 显示与声音设置",
           "https://www.bilibili.com/video/BV1s9L564Ewi/?t=2",
           "2–8 秒可见音量、灵敏度、全局光照、阴影质量、后期处理、反射品质、帧率限制、保存和返回。",
           "这里的保存只指保存配置。无具体推荐值或性能保证。", "firsthand"),
    source("levels", "v1.0 PC 实录 · 选关和双语委托",
           "https://www.bilibili.com/video/BV1s9L564Ewi/?t=23",
           "23–27 秒核山顶入口、地下安保通道、生态园、传送门四卡；简单、普通、困难；铁水公司、313 号调查委托和绿字。",
           "只用实机可见名称，初始视频后续三卡尚黑，不推定已开放或固定解锁方式。", "firsthand"),
    source("entry", "v1.0 PC 实录 · 山顶入口及计数",
           "https://www.bilibili.com/video/BV1s9L564Ewi/?t=30",
           "31–65 秒山顶入口先有 0/9、绿框物件、红门和斜面；80–235 秒数字从 1/9 到 3/9；358 秒回到主菜单。",
           "只用画面内已见空间和 HUD，未证实结算页或关卡分数。", "firsthand"),
    source("portal", "Steam 官方游戏演示 · 蓝色设施",
           "https://store.steampowered.com/app/4200130/Trigger_of_Silence/",
           "官方战斗演示 3–6、21–24、42–45 秒展示蓝色室内、发白光的圆形门及黑色支架。",
           "题面只使用门的环境构图，不把演示剪辑归作特定实际关卡顺序。"),
    source("columns", "官方截图 · 橙色高光柱",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4200130/8dc79c5d472e57a4a7d6f6bafb51b1e461c83bb0/ss_8dc79c5d472e57a4a7d6f6bafb51b1e461c83bb0.1920x1080.jpg?t=1774202297",
           "圆场上多根橙光柱、浅色围壁及明显波数计量。",
           "只用非写实光效、背景和角落界面。"),
    source("bigshadow", "官方截图 · 青绿室外巨大轮廓",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4200130/46e2e7618750400721f372033e0fef95018af83b/ss_46e2e7618750400721f372033e0fef95018af83b.1920x1080.jpg?t=1774202297",
           "青绿浓雾、细草、明亮天光及巨大虚构剪影。",
           "不推定生物名称、来源或交互。"),
    source("grass", "官方截图 · 青色草地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4200130/55e643ab4421dee7179c57dc952bb28eb011624c/ss_55e643ab4421dee7179c57dc952bb28eb011624c.1920x1080.jpg?t=1774202297",
           "青色草地、曲面远墙、镶边视角。",
           "不从颜色猜天气系统。"),
    source("white", "官方截图 · 白灰建筑",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4200130/e49ed0e3e013dc0e006128697a9eed0012057cb8/ss_e49ed0e3e013dc0e006128697a9eed0012057cb8.1920x1080.jpg?t=1774202297",
           "淡灰的方块与围壁、白色光点、上角 1/8 和下角状态条。",
           "建筑无具体名称，不推定视效可关闭。"),
]


GROUPS = [
    ("进游戏先选什么", "从不同实装入口决定首轮先了解什么。", [
        ("开始还是说明", "打开主界面，先点开始还是说明？",
         [("先读说明页，看清界面怎么用", "navigation_information_review"), ("直接开始，边玩边熟悉", "t")], "menu"),
        ("双语的委托", "选关上面有两段绿字，你会？",
         [("先读中文委托，看铁水公司出了什么事", "s"), ("先看下面有哪些关卡卡片", "q")], "levels"),
        ("山顶入口卡", "山顶入口亮着，你接下来？",
         [("先选难度，看三档怎么摆", "navigation_information_review"), ("按现在这档先进山顶", "t")], "levels"),
    ]),
    ("设置屏显示和手感", "已有真实滑条与画质调整，取舍简洁。", [
        ("暗景看着太暗", "山顶背景看得累，你想先试？",
         [("看看全局光照的几档", "creative_edit_trial"), ("先看看阴影质量影响哪一块", "a")], "settings entry"),
        ("让画面跑顺", "转动镜头时画面不舒服，你先检查？",
         [("打开设定看帧率限制", "creative_edit_trial"), ("调一调鼠标灵敏度", "t")], "settings"),
        ("反射或后期", "在画面设置只想先试一项，你选？",
         [("先试反射品质，看看画面有什么变化", "a"), ("先试后期处理，看暗场能否更清楚", "f")], "settings"),
    ]),
    ("音量调法", "用实际游戏菜单就能回答，包含一次开局取舍。", [
        ("滑条有两种", "设置左边有音量和灵敏度，先调哪个？",
         [("先调声音到舒服", "a"), ("先调镜头转起来更顺手", "t")], "settings"),
        ("保存图标", "改过设置后下一步，你会？",
         [("保存后马上进山顶试试", "t"), ("先把其余几项设置再过一眼", "navigation_information_review")], "settings levels"),
        ("开头场景太响", "山顶那局声音有点响，你下轮先做什么？",
         [("去主菜单把总音量调低", "creative_edit_trial"), ("先留着现在的声响，玩一次熟悉场景", "pace_flexible")], "settings entry"),
    ]),
    ("怎么选难度", "三档已由 PC 实录确认，有具体的重试取舍。", [
        ("普通和简单", "第一次进山顶，你会选哪档？",
         [("用简单先认关卡", "t"), ("上普通，试游戏原来的节奏", "k")], "levels entry"),
        ("有把握后", "已经熟悉山顶入口，下次还用同难度吗？",
         [("想调高一档试试", "k"), ("保留原档，留心关卡细节", "w")], "levels entry"),
        ("新地点先感受", "第一次走进后续关卡时，你愿意？",
         [("保持熟悉的难度，让自己专心看新场景", "w"), ("先用低一档感受和山顶有什么不同", "t")], "levels store"),
    ]),
    ("山顶的入口场景", "区分同关卡不同场景里的注意和路线。", [
        ("进场发绿光", "山顶第一次看到地上有绿框物件，你会？",
         [("走近看看框里是什么", "w"), ("先认清当前地方的出口和大门", "navigation_information_review")], "entry"),
        ("红门和斜坡", "山顶看到红门旁还有斜坡，你先看？",
         [("看看红门那边是什么颜色", "a"), ("走到斜坡边看看地图轮廓", "w")], "entry"),
        ("0/9出现", "进山顶看到左上 0/9，你的注意力在哪？",
         [("看过怎样一段数字才会变", "f"), ("先看看场地里地面长什么样", "w")], "entry"),
    ]),
    ("关卡剧情继续", "角色背景与实际可见地点带来的不同关注。", [
        ("313 号的任务", "读到自己是 313 号调查者，你先留意？",
         [("为什么会派我来公司内部", "s"), ("这次先要去的地点是哪儿", "q")], "levels store"),
        ("实验跑偏", "知道大伙在调查传送门实验，你更想？",
         [("接着找那个发光人形的线索", "s"), ("先看看新区域和山顶差在哪", "w")], "store levels"),
        ("黑卡没亮", "入口亮了，几个后续名字还黑着，先做什么？",
         [("记住后面的地点名再进场", "s"), ("先开亮着的山顶，玩到哪算哪", "pace_flexible")], "levels"),
    ]),
    ("明显的游戏视觉", "只选观看方向和反馈，不出现现实攻击动作。", [
        ("蓝圆门第一次进眼", "看到室内那道蓝圆门，你会？",
         [("看看亮圈外面的黑色框架", "a"), ("先看它在整个大厅的哪个位置", "w")], "portal"),
        ("橙光竖起来", "橙色光柱同时亮了，你眼睛先追什么？",
         [("看光把围墙照成什么颜色", "a"), ("先关注屏幕角落数字是否在变", "f")], "columns"),
        ("青色地面最安静", "来到青绿地面、场景还没乱起来，你会？",
         [("先看远处墙和草地", "w"), ("先把状态条看一眼", "management_status_review")], "grass bigshadow"),
    ]),
    ("这局结束后的选择", "在已有结果上决定重开、调设置或推进。", [
        ("没撑完整波数", "没撑完山顶这轮，回菜单后你先干什么？",
         [("马上重开，试着把前几波玩熟", "t"), ("先回难度栏换一档再进", "k")], "entry levels"),
        ("左上变化太快", "上一局没顾上数左上的波次，下次你会？",
         [("挑一轮专门留意计数怎么变", "f"), ("先只顾进关体验，不盯着数字", "pace_flexible")], "entry"),
        ("白灰场景结束", "白灰场景玩完，还愿意再开的理由？",
         [("想先把这段的波数目标做完整", "q"), ("想换场景看另一种灯光", "a")], "white portal"),
    ]),
    ("科幻故事感受", "三种具体事实的回忆。", [
        ("年份是2040", "开场写着 2040 年，你最先想起什么？",
         [("看起来不远的未来出了怪事", "s"), ("进公司才知道后续地方会换风格", "w")], "store levels"),
        ("发光人形出现", "传送门里先出来的是发光的人形，你最在意？",
         [("他究竟为什么控制传送门", "s"), ("这个人影在场景里特别有记忆点", "a")], "store"),
        ("双语绿字", "委托在黑底上用两段绿字，你最记得？",
         [("313 号接到特殊委托", "r"), ("画面像一张旧式屏幕", "a")], "levels"),
    ]),
    ("关卡空间回看", "从不同已证实形状回想体验。", [
        ("山顶空间", "想起山顶入口，你印象更深的是？",
         [("红门越来越清楚的那个角落", "a"), ("斜坡让场地有不同的高度", "w")], "entry"),
        ("青光轮廓", "青绿场景里，你先想到哪样？",
         [("雾里冒出来的巨大轮廓", "r"), ("草丛与天光形成的颜色层次", "a")], "grass bigshadow"),
        ("环形入口", "想起蓝色设施那道门，你喜欢哪点？",
         [("中间白圆和外框对得很整齐", "a"), ("远远就能找到关键的地方", "f")], "portal"),
    ]),
    ("设置和清晰度回看", "识别画面、反馈与自定义的取向。", [
        ("改了画质", "调过画质之后，什么让你觉得合适？",
         [("暗背景还有细节，不糊成一块", "a"), ("有变化时我能更快认清界面", "f")], "settings entry"),
        ("自己调音量", "回想调过音量，为什么有必要？",
         [("想让画面气氛刚刚好", "a"), ("想让自己玩久一些也舒服", "pace_flexible")], "settings"),
        ("高亮与数字", "橙色高光柱和计数同时出现，你更记得？",
         [("巨大光柱一下占满画面", "a"), ("角落计数让我知道打到哪了", "f")], "columns entry"),
    ]),
    ("留下来再进", "回想实际选关、状态或故事动机。", [
        ("难度用顺", "玩过普通和简单后，哪点值得再开？",
         [("想挑战一下更高那档", "k"), ("想按习惯的一档把地图走熟", "w")], "levels"),
        ("地名吸引自己", "看到地下安保通道、生态园几张卡，你当时想？",
         [("想看同一处公司里面为什么差这么多", "s"), ("这些地点一听就想换着看看", "w")], "levels store"),
        ("从山顶继续", "第一次山顶打完一段，你接着玩是为了？",
         [("想把这次看到的 9 波做完", "q"), ("想多留意它那种冷色画面", "a")], "entry"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TRSLS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'TRSL_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的人物悬念、选关、显示设置、关卡画面和可读性偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="triggerofsilencesteam", title="寂灭扳机", game_ids=["steam-4200130"],
    scope="LUO YUXIN 的 2026 年 Steam Windows 单人《寂灭扳机》正式本体，默认 v1.0 的简中界面。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "完整实录片头显示 v1.0 并指向本体 App 4200130，已逐帧核对主菜单、设置、选关与山顶入口。",
        "后续场景或高难只需体验过才答，同槽都有开局或基础设置替换。排除 4200380 试玩和 5608080《异常》。",
    ],
    modes=[dict(id='default', label="寂灭扳机 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
