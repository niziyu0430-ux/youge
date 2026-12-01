from question_authoring import SIGNALS, pack


PREFIX = "XILLIA468"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中 PC 标准版", "https://store.steampowered.com/app/2246670/Tales_of_Xillia_Remastered/?l=schinese", "official_store", "准确简中名称、首轮 GRADE、队伍、双角色和原 PC 正式功能。", "独立 Windows 重制本体"),
    reference("ASIA", "万代南梦宫亚洲发售公告", "https://www.bandainamcoent.asia/hk-tc/news/20251030-01", "official_documentation", "Steam 10 月 31 日、裘德与蜜拉、世界和新增功能，以及标准与豪华区别。", "使用已验证的简中名称"),
    reference("GUIDE", "万代南梦宫欧洲重制版新手指南", "https://en.bandainamcoent.eu/tales-of/news/beginner-guide-the-world-of-xillia", "official_documentation", "王都医院和山中神殿、四大精灵、角色与玩偶、GP 解锁节点、伙伴共鸣、GRADE。", "同一 Steam 重制版"),
    reference("NEW", "万代南梦宫重制功能说明", "https://www.bandainamcoent.com/news/tales-of-xillia-remastered-whats-new", "official_documentation", "5000 GRADE、半价、自动存档、遇敌开关、跑与冲、支线沙漏、宝藏图标、NEW、批选素材、剧情跳过、日英配音和字幕。", "采用正式已实装功能"),
    reference("PATCH", "万代南梦宫 1.0.3 官方更新", "https://www.bandainamcoent.com/news/tales-of-xillia-remastered-update-version-1-0-3", "official_documentation", "12 月 5 日公开更新、包括 Steam。", "不将 Switch 的随后更新套到 PC"),
    reference("DEPOT", "Windows 公开版本记录", "https://steamdb.info/app/2246670/depots/", "community_reference", "public 20945273。", "用于分发证据"),
    reference("FIRST", "中文 PC 重制版玩家实玩与对照", "https://store.steampowered.com/app/2246670/_Remastered/?curator_clanid=33042543&l=schinese", "firsthand_gameplay", "首轮 GRADE 加成和开关、可配遇敌、标注宝箱和限时支线、伙伴对话。", "只采用 Steam 本体玩家的重制版体验"),
    reference("CNPLAY", "中文重制版读者实玩", "https://www.taptap.cn/moment/737721106848285002", "firsthand_gameplay", "双主角和重制版自动存档、冲刺、共鸣共同玩法。", "与官方 PC 版功能及官方术语对照"),
    reference("CLIP", "官方 Steam 重制上市演示", "https://www.youtube.com/watch?v=zvZpDLXA804", "official_documentation", "重制画面、同伴、舞台两名主角与故事正式发布。", "非续作与 PS3 旧版"),
]


SLOTS = [
    ("从谁看里泽麦锡亚", "开档和重读按确切剧情视角决定。", [
        ("新开档时裘德和蜜拉都能选。你更想从谁开始？", "STORE ASIA GUIDE",
         [("选裘德，从王都医院知道发生了什么", "p"), ("选蜜拉，先看四大精灵和她的事", "r")]),
        ("读到两人在王都碰见，你这时更想跟哪条线？", "GUIDE ASIA",
         [("弄清裘德觉得医院哪里反常", "p"), ("顺着蜜拉追精灵消失这件事", "s")]),
        ("已经走完一位主角的故事。下一次想先做什么？", "STORE GUIDE",
         [("换个主角重开，补另一人的开头", "s"), ("留当前进度，先看还没做的支线", "c")]),
    ]),
    ("开场的 GRADE", "同一版首轮已有的商店与开关。", [
        ("第一次进 GRADE 商店，手里已经给了 5000 点。你先怎么用？", "NEW GUIDE",
         [("先开一点成长加成，省时间看故事", "s"), ("先按原来的节奏玩，有需要再开", "t")]),
        ("GRADE 里有道具半价。走到需要常补货的地方，你会？", "NEW",
         [("开启半价，补货时少花点钱", "y"), ("先留原价，平常缺什么才买什么", "q")]),
        ("买过的 GRADE 效果能在设置里关掉。经验涨得太快，你会？", "NEW GUIDE FIRST",
         [("关掉经验加成，按自己的节奏练", "t"), ("留着开，省时间接着跑故事", "s")]),
    ]),
    ("三种地图标记", "在即时路口依地图确定不同目标。", [
        ("小地图上，宝箱和素材点都亮着。你先绕向哪边？", "NEW FIRST",
         [("先看看宝箱里有什么", "c"), ("先收素材，回去能交给商店", "b")]),
        ("走到下一片区域，路线与目的地标记不同方向。怎么走？", "NEW ASIA",
         [("先照目的地图标，继续主线", "q"), ("先走另一边，看看那块图有什么", "w")]),
        ("小地图标出了还没找到的海盗宝藏。你会？", "NEW FIRST",
         [("顺路去看看藏在哪儿", "c"), ("先不折返，按现在的路线往下", "g")]),
    ]),
    ("赶路怎么开设置", "在地图间实际切换遇敌、冲刺及存档。", [
        ("只想折回去捡漏掉的宝箱。你会怎样过这段野外？", "NEW ASIA",
         [("关遇敌，直接去看宝箱", "c"), ("留着遇敌，顺便练熟共鸣", "t")]),
        ("地图上能把跑步切成冲刺。你第一次走这条岔路会用吗？", "NEW CNPLAY",
         [("先跑慢点，看看路旁有没有东西", "w"), ("先冲到地图另一头，再回来看", "q")]),
        ("剧情刚过，碰上了重制版的自动存档。你想在哪停？", "NEW",
         [("这个节点就停，下次接着读", "y"), ("再走一小段，看看下一张地图", "w")]),
    ]),
    ("成长和商店供给", "在本体 GP、素材交付和新货中的即时选择。", [
        ("升级拿到点数，成长界面有几格能开。你会先点什么？", "GUIDE",
         [("优先开离角色新能力近的节点", "b"), ("先补现在用得上的属性", "y")]),
        ("店铺发展页能一口气选中加成素材。你想怎么交？", "NEW",
         [("直接用批选，让店尽快升上去", "f"), ("单样挑，给之后留点材料", "y")]),
        ("商店新货跟着 NEW 标记。你进店第一眼先看什么？", "NEW",
         [("先翻新到的东西，找没见过的", "c"), ("先把打算买的补上，再管新货", "q")]),
    ]),
    ("支线要不要绕", "沙漏、感叹号和世界地图追踪各有可核取舍。", [
        ("有人头上是沙漏，主线目的地也标好了。你先去哪？", "NEW ASIA FIRST",
         [("先找沙漏那位，把限时支线看看", "o"), ("先往主线走，保持现在的节奏", "g")]),
        ("小地图刚刷出带感叹号的人。你走过去还是继续找素材？", "NEW FIRST",
         [("过去说句话，看看他有什么事", "o"), ("沿着眼前的路找素材，等会儿回来", "b")]),
        ("世界地图已标上你选的支线目的地。你现在想怎么走？", "NEW",
         [("先顺这个标记把支线推进", "q"), ("主线一起做，到了附近再去", "y")]),
    ]),
    ("队里的对话听多久", "重制的显示、自动跳过与配音适配不同目的。", [
        ("裘德他们又有一段小短剧可看。赶着进下一张图，你会？", "NEW FIRST",
         [("停下来，把他们的话听完", "o"), ("先跑图，这次让短剧过去", "q")]),
        ("重读看过的事件时，可以让设置自动跳过。你会打开吗？", "NEW",
         [("打开，把时间留给没看过的", "w"), ("关着，再听听这一轮角色说了什么", "s")]),
        ("日英配音都能选。想再读同一段蜜拉的剧情，你会？", "NEW ASIA",
         [("换另一种配音，感受不同演法", "a"), ("留熟悉的配音，专心看剧情", "r")]),
    ]),
    ("图标和队伍安排", "其他独有的 UI 与共鸣设置。", [
        ("共鸣伙伴能换。刚遇到新的队员，你会怎么选？", "GUIDE CNPLAY",
         [("试试新伙伴给的支援", "i"), ("先用熟悉的一对，之后再换", "t")]),
        ("捡到一件东西，菜单上有 NEW。你会先做什么？", "NEW",
         [("打开物品看它有什么用", "p"), ("记着有新东西，先走完这段路", "q")]),
        ("漆黑羽毛兑换处能看物品说明。你会先翻哪边？", "NEW",
         [("逐个看描述，确定最想换什么", "y"), ("先看没见过的东西，凭兴趣选", "c")]),
    ]),
    ("两条线留下什么", "回顾早期双主人公、伙伴和不同气质的世界。", [
        ("最早认识裘德和蜜拉时，你更记得哪一幕？", "GUIDE ASIA CLIP",
         [("裘德从医院发现异常", "p"), ("蜜拉为了精灵从神殿出发", "s")]),
        ("开始从另一位主角看同一件事，哪种感觉更好？", "STORE GUIDE",
         [("能把上一轮没见的部分补上", "c"), ("同一件事里，人物心思变清楚了", "s")]),
        ("艾莉洁带着会说话的玩偶加入时，你最容易记住什么？", "GUIDE FIRST",
         [("她和玩偶一起出现的样子", "a"), ("她慢慢和其他同伴更熟了", "o")]),
    ]),
    ("改版后的第一次", "回想图标、冲刺及自动功能真正怎样改变游玩。", [
        ("第一次发现地图会标上漏掉的宝箱，你更喜欢它哪点？", "NEW FIRST",
         [("能把遗漏的东西补回来", "c"), ("不再反复查这块图，能早点走下一段", "q")]),
        ("第一次用冲刺跑远一点的路，你更在意什么？", "NEW CNPLAY",
         [("跑出去之后，能快点去看下一处", "w"), ("切回普通跑步时，可以慢慢看景", "a")]),
        ("第一次知道开场就有 GRADE 商店，你最喜欢哪点？", "NEW GUIDE",
         [("能自己定想保留多少难度", "i"), ("能少一些来回，把故事读得连贯", "s")]),
    ]),
    ("同伴和配合的记忆", "把实际机制与队伍故事作两种回答。", [
        ("第一次找到合适的共鸣搭档，你记住什么？", "GUIDE CNPLAY",
         [("本来各做各的，配起来顺手了", "b"), ("发现不同伙伴真的有不同的支援", "p")]),
        ("读过蕾雅决定陪裘德走下去的那段，你更在意？", "GUIDE FIRST",
         [("她是怎么把想法说出来的", "o"), ("从她的决定看到故事接下来的走向", "s")]),
        ("队伍小短剧经常插在赶路之间。你喜欢哪种？", "NEW FIRST",
         [("听角色闲聊，关系看得更清楚", "o"), ("轻松聊几句后再进下一段，节奏舒服", "h")]),
    ]),
    ("探索和发展回顾", "经验来自搜寻、即时规划和菜单整理。", [
        ("第一次把素材交给店铺发展，哪点比较让你有成就感？", "NEW",
         [("店里终于有了新东西", "g"), ("路上捡的材料派上了用场", "b")]),
        ("如果做过一个沙漏任务，你更记得什么？", "NEW FIRST",
         [("在它消失前终于做完了", "k"), ("专门绕路后听见的新故事", "o")]),
        ("看见新物品有 NEW 标记后，你觉得它最方便的地方是？", "NEW",
         [("不用到处翻就能找到刚捡的", "y"), ("看见有没见过的东西，愿意多看一眼", "c")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "初代 Xillia 的重制本体。以首轮 GRADE、自动存档、图标和冲刺等新增功能为主，兼顾原版保留的双视角、共鸣、角色与系统。不用《无尽传奇2》、数字豪华升级或另购增益。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.tales-of-xillia-remastered", "无尽传奇 Remastered", ["steam-2246670"],
    "DOKIDOKI GROOVEWORKS 与 BANDAI NAMCO Studios 开发的《无尽传奇 Remastered》（Tales of Xillia Remastered），Steam Windows 2025-10-31 正式版，公版 20945273，PC 1.0.3。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("官方 1.0.3 已发布到 Steam，区别主机另行补丁。",
           "不把关闭路上遇敌说成能关闭剧情事件。本体中一周目即可进 GRADE，所需点数以开场给出的 5000 为准。",
           "选裘德或蜜拉发生在开档，题目不假设通关前能随时换剧情视角。",),
)]
