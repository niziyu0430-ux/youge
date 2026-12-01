"""勇者传承的 Steam 原生本体专属问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'HRLG_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Bee Studio 的 Steam 简中店铺",
           "https://store.steampowered.com/app/4347800?l=schinese",
           "普通村民接英雄召集令、七神器、随机秘境、商人与祭坛、装备和护符养成、魔灵图鉴、四元素精灵、个人领地。",
           "2026 年公开 Windows 简中本体；未采用活动或多人内容。"),
    source("resolution", "开发者公告 · 游戏体验优化",
           "https://steamcommunity.com/games/4347800/announcements/detail/1823825466504571",
           "更新正文明确已有屏幕分辨率设置及页面读取改善。",
           "不据此假定有画质、音量或全屏的具体选项。"),
    source("water", "官方秘境画面 · 水蓝方格",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4347800/b23b4250bd67e0ef8c193a6595cefdbfcc715486/ss_b23b4250bd67e0ef8c193a6595cefdbfcc715486.1920x1080.jpg?t=1792754661",
           "水蓝场景有四方连通的道路、图标和容器。",
           "随机图，局部截图不代表每次都出现。"),
    source("lava", "官方秘境画面 · 棕红路线",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4347800/0dd4e27d1145f5260da5c04b84457e551a8f7c83/ss_0dd4e27d1145f5260da5c04b84457e551a8f7c83.1920x1080.jpg?t=1792754661",
           "棕红分段路线有带感叹号和问号的地点图标。",
           "不据此认定问号中的固定结果。"),
    source("sand", "官方秘境画面 · 沙黄色分岔",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4347800/da7dc58c2d1ae191bd976fa039e0a0f748cdcc77/ss_da7dc58c2d1ae191bd976fa039e0a0f748cdcc77.1920x1080.jpg?t=1792754661",
           "三条不同方向的方格路、植物和容器。",
           "仅需玩家经历类似生成图。"),
    source("ice", "官方秘境画面 · 冰蓝道路",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4347800/517c57135bdbfe215a70bbbf8070d30f8f32c6c2/ss_517c57135bdbfe215a70bbbf8070d30f8f32c6c2.1920x1080.jpg?t=1792754661",
           "冰蓝色窄道、文字浮层及图标。",
           "不假定冰面影响角色数值。"),
    source("village", "官方画面 · 聚落入口",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4347800/d4f1813665c812908482acc58aa2cb08717d53e3/ss_d4f1813665c812908482acc58aa2cb08717d53e3.1920x1080.jpg?t=1792754661",
           "聚落中有蓝色传送门、角色、建筑、底部功能图标。",
           "与个人领地菜单区分。"),
    source("gear", "官方画面 · 装备收藏页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4347800/80d5b5a8a7d1c3bfade27e07026003a0750a3e9d/ss_80d5b5a8a7d1c3bfade27e07026003a0750a3e9d.1920x1080.jpg?t=1792754661",
           "角色预览、按品质区分的多个外观卡片及未得栏位。",
           "不据图设定颜色的具体稀有度顺序。"),
    source("appearance", "官方画面 · 装扮和人物预览",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4347800/d20034d0548fa9e8a46cabed3971aaa1a4e4f444/ss_d20034d0548fa9e8a46cabed3971aaa1a4e4f444.1920x1080.jpg?t=1792754661",
           "大幅人物预览、头部造型卡片列表及锁定/问号栏位。",
           "只问已看到的装扮或界面，不假定获得途径。"),
    source("imprint", "官方画面 · 印刻确认",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4347800/6b5f9465d5e1c5f25cba22f78e16b8358f24b201/ss_6b5f9465d5e1c5f25cba22f78e16b8358f24b201.1920x1080.jpg?t=1792754661",
           "印刻页有装备槽、两段效果说明、数量和确认按钮。",
           "比较虚拟效果，不臆造材料名和消耗。"),
]


GROUPS = [
    ("秘境开路", "在随机岔路按眼前兴趣与已知目标做取舍。", [
        ("水蓝环路", "水蓝秘境的环路分成两边，你先走哪边？",
         [("走还没看过的那边", "w"), ("走一眼能认出道具的那边", "q")], "water store"),
        ("棕红岔道", "棕红地图冒出问号，你要过去吗？",
         [("拐去看看是什么", "w"), ("先把眼前这条路走完", "q")], "lava store"),
        ("沙色三岔", "沙地一口气分了三岔，你选哪边？",
         [("沿能看见容器的岔路走", "c"), ("先逛没见过的那一侧", "w")], "sand"),
    ]),
    ("临时遇见的东西", "比较随机事件与继续清层的取舍。", [
        ("迷失的商人", "秘境碰见迷路的商人，要停吗？",
         [("停一下，看他带了什么", "navigation_information_review"), ("接着走，先过这一层", "q")], "store"),
        ("老祭坛", "路上见到古老祭坛，你会？",
         [("走过去看看有何反应", "w"), ("先把当前这段秘境跑完", "q")], "store"),
        ("冰道提示", "冰蓝地图弹出提示，你先干什么？",
         [("读明白再选下一格", "navigation_information_review"), ("沿原路继续，等碰到再看", "pace_flexible")], "ice"),
    ]),
    ("处理新装备", "新物件有不同优点时，怎么处理。", [
        ("新层换装", "下一档装备出来了，你先看哪里？",
         [("先读它随机出来的词条", "b"), ("先看角色换上去的样子", "a")], "store gear"),
        ("对比印刻", "印刻页两段说明都出来了，你会？",
         [("仔细对比再按确认", "b"), ("保留手上熟悉的效果", "t")], "store imprint"),
        ("词条普通", "拿到件词条一般的新装，你会？",
         [("先养手里经常用的那件", "g"), ("把新装放进搭配里试一轮", "i")], "store"),
    ]),
    ("搭技能和精灵", "装备之外的虚拟养成取舍。", [
        ("主动技刚换", "换了一个主动技，你先做什么？",
         [("顺手调一下配套的被动", "b"), ("先照旧跑几格试手感", "t")], "store"),
        ("四元素选择", "要换元素精灵，你按什么挑？",
         [("挑能力适合当前搭配的", "b"), ("带之前没怎么用过的那只", "i")], "store"),
        ("被动配不配", "眼前的被动技你没用过，你会？",
         [("先试试它和旧主动技的搭配", "i"), ("继续练已经熟悉的组合", "t")], "store"),
    ]),
    ("回到聚落和领地", "看看下一次出发前先照顾哪块。", [
        ("传送门亮着", "聚落里传送门亮着，你会马上进吗？",
         [("先进秘境看这次的地图", "w"), ("先从底栏打开角色看看", "management_status_review")], "village store"),
        ("一项领地建设", "今天只想做一件领地的事，你选？",
         [("去研究一项科技", "y"), ("先建设一个设施", "g")], "store"),
        ("门边的人物", "准备进门却看到旁边有人，你会？",
         [("先凑过去看看这个角色", "r"), ("先进去跑一层秘境", "q")], "village store"),
    ]),
    ("整理收集", "图鉴和护符不是同一个目标。", [
        ("魔灵记下来了", "新魔灵进了图鉴，你先看？",
         [("看它能不能凑出一组羁绊", "b"), ("翻一翻还缺哪只", "c")], "store"),
        ("护符加词缀", "护符新出一条词缀，你接下来想？",
         [("围绕它试一套新搭配", "i"), ("接着养手里那块常用护符", "g")], "store"),
        ("造型还空一格", "装扮页有个空位，你会？",
         [("看看还有哪些造型没拿到", "c"), ("先把手上能试的造型搭起来", "a")], "appearance"),
    ]),
    ("跌倒后的安排", "失败不扣长期成长时如何继续。", [
        ("没到下一层", "这趟没到下一层，你打算？",
         [("原搭配再来一次，找找手感", "t"), ("调整技能再出发", "b")], "store"),
        ("地图刷新", "再进秘境换了张地图，你会？",
         [("走没见过的图标那条路", "w"), ("继续处理这层的明确目标", "q")], "store lava"),
        ("已有的成长", "下一趟出发前，发现成长还在，你会？",
         [("看看上趟存下了哪些收获", "management_status_review"), ("直接接一趟，看看新路线", "pace_flexible")], "store"),
    ]),
    ("出发前改什么", "给准备工作和直接游玩不同入口。", [
        ("分辨率按钮", "回到游戏发现窗口大小不习惯，你会？",
         [("先进设置调到顺眼为止", "creative_edit_trial"), ("就用现有画面继续昨晚的进度", "pace_flexible")], "resolution store"),
        ("角色的穿戴", "聚落的装备页和装扮页，你会先开哪个？",
         [("先看装备要不要换", "b"), ("先看角色穿成什么样", "a")], "gear appearance"),
        ("神器故事", "看到英雄召集令，你先留意哪件事？",
         [("一位普通村民怎么被叫来的", "s"), ("一共有几件神器等着找", "q")], "store"),
    ]),
    ("探索记忆", "回想已经进入过的秘境引人继续的原因。", [
        ("陌生一层", "头一回走进陌生的秘境，你爱看什么？",
         [("新布局到底通去哪儿", "w"), ("提示和图标能不能马上读懂", "f")], "store water"),
        ("从森林到熔岩", "森林和熔岩秘境，什么变化最明显？",
         [("两种地图的颜色和地形", "a"), ("遇见的魔物和事件变了", "w")], "store"),
        ("沙色和冰蓝", "想起冰蓝窄道和沙地岔路，你更在意？",
         [("一冷一暖，一眼认得出", "a"), ("路的形状不同，逛法也不同", "w")], "ice sand"),
    ]),
    ("成长回顾", "找出对具体长线系统的偏爱。", [
        ("印刻的反馈", "回想第一次印刻，你最在意？",
         [("确认以后，描述真的变了", "f"), ("它能留在我常用的那一套里", "b")], "imprint store"),
        ("图鉴羁绊", "一组魔灵羁绊终于齐了，你更喜欢？",
         [("空缺被补上那一下", "c"), ("看它给现有技能加了什么", "b")], "store"),
        ("每二十层换档", "装备升到下一档，你更享受？",
         [("明显感觉角色往前走了一截", "g"), ("新词条又能换一种搭配", "b")], "store"),
    ]),
    ("角色和剧情回看", "辨认角色形象与叙事线索。", [
        ("七件神器", "说起七神器，你对什么最有印象？",
         [("从小村出发，竟然要走遍七块大陆", "s"), ("名字各不相同，想把它们都认一遍", "c")], "store"),
        ("角色装扮", "给角色换了造型，最开心的是？",
         [("换完一眼就是自己的角色", "a"), ("找到了以前列表里空着的那款", "c")], "appearance"),
        ("聚落里的蓝门", "想起出发前那道蓝门，你先想到？",
         [("门后会出现下一张随机图", "w"), ("门口那几个常见的角色", "r")], "village store"),
    ]),
    ("再打开的理由", "从进度、试配或轻松重复的取向回顾。", [
        ("没通关也没白打", "倒下却保留成长，哪里最合你胃口？",
         [("前面花的时间还能接着算", "g"), ("心里没负担，可以试另一套", "i")], "store"),
        ("基地造了东西", "自己的领地添了新东西，你会记得？",
         [("这里是我一点点建起来的", "y"), ("这下出门前能换个准备法", "b")], "store"),
        ("再玩一层", "你想多玩一层，多半因为？",
         [("想看看下一层长什么样", "w"), ("想把这段成长目标做完", "q")], "store water"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'HRLGS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'HRLG_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的探索、养成、收藏与界面偏好；精灵、神器和秘境均指虚构系统。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="herolegacybeesteam", title="勇者传承", game_ids=["steam-4347800"],
    scope="Bee Studio 的 Steam Windows 简中《勇者传承》2026 年标准本体，覆盖单人秘境与持续养成。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方店铺显示有多人，也有单人。题面未采用赛季、实时匹配、全服活动或内购。",
        "深层养成项以同题位的普通装备、技能选择或探索作为可替换情境。",
    ],
    modes=[dict(id='default', label="勇者传承 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
