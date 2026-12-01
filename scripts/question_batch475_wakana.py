"""哇咔纳传说 Steam Windows 正式本体专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'WAKANA_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "OrangeTiger Windows 正式本体与中文角色介绍",
           "https://store.steampowered.com/app/2489950/Tales_Of_Wakana/?l=schinese",
           "点点公主寻找勇气宝石，路经独立的主线和支线并与豆豆、兔酱相遇；三系法术、强化之星武器升级、迷宫、跳关、塔防和挑战已经列入本体。",
           "正式本体发售资料。"),
    source("NEWS", "OrangeTiger 本体更新公告（官方 Steam 新闻接口）",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2489950&count=15&maxlength=0",
           "六月补丁加入回存档点、关闭震动、第二只营地宠物史莱姆和选择宠物；第5关塔防调整；七月公告已完成列表含音乐盒、Boss 连战。",
           "只采用新闻中已更新的条款。"),
    source("ACH", "正式本体 Steam 成就",
           "https://steamcommunity.com/achievements/2489950",
           "初始关，第二关至第八关，塔防第五关，三系天赋和圆球、雷霆链等技能都有实装完成记录。",
           "不从成就反推解锁时刻或题中选项会导致何种战果。"),
    source("CAVE", "官方实机：紫石洞对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2489950/57e22c4f78754a64f440b2e1105e16c428252b6a/ss_57e22c4f78754a64f440b2e1105e16c428252b6a.1920x1080.jpg?t=1787390974",
           "点点与豆豆的紫石洞实机，带发光的矿石和夕阳下的奔跑台词。",
           "发行商为此 Windows 本体提供的实机截图"),
    source("STORY", "官方实机：点点与豆豆",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2489950/611ee2fe385549ce7f690c25d10675a2697cc2c7/ss_611ee2fe385549ce7f690c25d10675a2697cc2c7.1920x1080.jpg?t=1787390974",
           "章节名点点与豆豆，洞穴里有粉紫发亮的水晶和石像，出现角色玩笑对白。",
           "发行商为此 Windows 本体提供的实机截图"),
    source("TILES", "官方实机：麻将牌平台",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2489950/5aaade72bb9146f7d05ba01636e1040bdda552de/ss_5aaade72bb9146f7d05ba01636e1040bdda552de.1920x1080.jpg?t=1787390974",
           "麻将牌风格的方块悬在洞室，中央另有可见钥匙。",
           "发行商为此 Windows 本体提供的实机截图"),
    source("NEON", "官方实机：霓虹树与平台",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2489950/adaafcf0c8f15986334569c1c9dfd9779c92711d/ss_adaafcf0c8f15986334569c1c9dfd9779c92711d.1920x1080.jpg?t=1787390974",
           "暗色场景画着发光轮廓的树、台阶、小方块，界面上有地图。",
           "发行商为此 Windows 本体提供的实机截图"),
    source("TREE", "官方实机：武器界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2489950/6596c508ea7514a07d24f9274a466977e0be9f71/ss_6596c508ea7514a07d24f9274a466977e0be9f71.1920x1080.jpg?t=1787390974",
           "装备树列出剑刃路线与战斧路线，显示圣诞小拐杖等项目。",
           "发行商为此 Windows 本体提供的实机截图"),
    source("CHESS", "官方实机：黑白棋盘",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2489950/83045b5674d0d2b46953c947a5c91f9431678b60/ss_83045b5674d0d2b46953c947a5c91f9431678b60.1920x1080.jpg?t=1787390974",
           "人物站在黑白方阵、棋子与普通木平台之间。",
           "发行商为此 Windows 本体提供的实机截图"),
    source("LENS", "官方实机：夜巡者美瞳",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2489950/b9934dd57176c0d0c670a6597104bf8e359bde1c/ss_b9934dd57176c0d0c670a6597104bf8e359bde1c.1920x1080.jpg?t=1787390974",
           "道具窗确切标出夜巡者美瞳可解锁变身。",
           "发行商为此 Windows 本体提供的实机截图"),
    source("FOREST", "官方实机：暗绿林中平台",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2489950/40eaf4a11a7a554c86f0edbc0852444d5c8e81fe/ss_40eaf4a11a7a554c86f0edbc0852444d5c8e81fe.1920x1080.jpg?t=1787390974",
           "显示暗绿背景、挂藤、多个木平台以及右上角小地图。",
           "发行商为此 Windows 本体提供的实机截图"),
    source("PINK", "官方实机：粉色标记的树林",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2489950/4f2437ba09f24022841ee1fa5473ab999578291a/ss_4f2437ba09f24022841ee1fa5473ab999578291a.1920x1080.jpg?t=1787390974",
           "亮色树林、粉色标记和界面角落的小地图均入镜。",
           "发行商为此 Windows 本体提供的实机截图"),
]


GROUPS = [
    ("点点的地图", "区分顺着故事继续和自己改路线。", [
        ("地图新格", "点点刚在地图上开出新关，你去哪？",
         [("去看新关怎么开场", "q"), ("回上一关补个漏", "c")], "STORE NEWS"),
        ("打开支路", "大地图上主线旁开了支关，你走哪格？",
         [("先走去勇气宝石的主线", "s"), ("先看没走过的支关", "w")], "STORE"),
        ("树林小图", "林中几层平台看着差不多，你怎么走？",
         [("看小地图认自己在哪层", "navigation_information_review"), ("先跳去没上过的平台", "w")], "FOREST"),
    ]),
    ("童话对白", "区分角色好奇和场景探索的注意优先。", [
        ("树林管理员", "到了迷雾森林，你先找什么？",
         [("先找管理员兔酱说话", "r"), ("先认栈道和周围的路", "w")], "STORE FOREST"),
        ("紫矿洞", "豆豆在紫矿洞说笑，你接下来做什么？",
         [("站住看他说完", "s"), ("接着看水晶后面还有什么", "w")], "CAVE STORY"),
        ("石中剑", "路上遇到找石中剑的豆豆，你还有几分钟。",
         [("多听听他在找什么", "r"), ("去下一段路看看", "q")], "STORE"),
    ]),
    ("装备与能力", "区分深化已经在玩的路线和尝试变化。", [
        ("装备分支", "强化之星只够先升一路，你先点哪边？",
         [("接着升我顺手的那一路", "g"), ("从剑换斧或反过来，试另一边", "b")], "STORE TREE"),
        ("法术页", "冰、电、风都能选，你想先留哪类？",
         [("保留最熟的那一系", "t"), ("换成最近没怎么用的", "b")], "STORE ACH"),
        ("小拐杖", "装备页翻到圣诞小拐杖，你会做什么？",
         [("换上看小红帽拿着什么样", "a"), ("留着现用装备，接着闯关", "q")], "TREE STORE"),
    ]),
    ("关内岔线", "比较拿道具、看关卡和推进当下进度。", [
        ("空中钥匙", "麻将牌上方有把钥匙，你先做什么？",
         [("先跳过去拿钥匙", "c"), ("先看看周围几块平台怎么接", "p")], "TILES"),
        ("棋盘房", "看到两块大棋盘，你会先往哪儿走？",
         [("走近看棋子怎么排的", "p"), ("沿普通木平台往前探", "w")], "CHESS"),
        ("关卡边角", "主路旁露出一个宝箱，你现在去拿吗？",
         [("先绕过去开箱", "c"), ("接着跑主路，过关以后再回", "q")], "STORE"),
    ]),
    ("玩得顺不顺", "区分调整读图条件和靠重复熟悉的偏好。", [
        ("震动开关", "放法术时屏幕晃得厉害，你怎么选？",
         [("去设置关掉震动", "pace_flexible"), ("留着震动，再打一段适应一下", "t")], "NEWS"),
        ("黑底跳台", "黑底里只有跳台边缘发光，你先做什么？",
         [("站一会儿看清台阶", "p"), ("先跳一小段熟悉间距", "t")], "NEON"),
        ("回存档点", "在一关里绕回来好几次，你接下来怎么走？",
         [("从菜单回存档点重新认路", "navigation_information_review"), ("留在这里查还没走过的岔口", "w")], "NEWS STORE"),
    ]),
    ("营地歇脚", "区分营地养成、休息和进下一关的时机。", [
        ("回到营地", "一关过完，回到营地，你先干什么？",
         [("进装备页看看能不能升级", "g"), ("直接回大地图选下一关", "q")], "NEWS TREE"),
        ("营地宠物", "营地商店有会补状态的史莱姆，你怎么选？",
         [("换上史莱姆，带它玩一关", "b"), ("继续带现在这只", "h")], "NEWS"),
        ("夜巡眼睛", "刚拿到夜巡者美瞳，你想现在看变身吗？",
         [("先试试变身的样子", "a"), ("先走完当前这关", "q")], "LENS"),
    ]),
    ("关卡特别玩法", "比较重玩和切换活动，也问普通新关体验。", [
        ("关卡二通关", "第二关过了，你今晚还能玩一小会儿。",
         [("重进第二关，试个更熟的走法", "t"), ("上地图去下一关看看", "w")], "ACH NEWS"),
        ("竞速再来", "一段竞速已经过了，你还会留多久？",
         [("再跑一遍，看能不能快一点", "k"), ("收工，去找别的支关", "w")], "STORE"),
        ("塔防第五关", "打过第五关塔防，你下次上线先玩哪段？",
         [("回第五关再过几波", "t"), ("选个有跳台的普通关", "w")], "NEWS STORE ACH"),
    ]),
    ("画面留下什么", "观察关注场景画面、人物或路线的习惯。", [
        ("林中粉记号", "亮树林里有粉色标记，你更想多看什么？",
         [("看标记指的方向", "navigation_information_review"), ("看看粉色和树影配在一起的样子", "a")], "PINK"),
        ("洞里像素", "紫矿洞那段快走到头了，你会在哪儿停？",
         [("去水晶和石像边上看看", "a"), ("站在豆豆旁把对白看完", "s")], "STORY"),
        ("萌系点点", "刚看到红帽点点，你还没走远，会注意什么？",
         [("点点的红衣和白头发", "a"), ("最早的关卡往哪边展开", "w")], "STORE"),
    ]),
    ("点点这段故事", "区分对白趣味、身体叙事和角色的目标。", [
        ("开场动机", "回想点点想当勇者，你最记得哪件事？",
         [("她为什么想证明自己", "r"), ("她上路后一路遇见的人", "s")], "STORE"),
        ("遇到兔酱", "想起兔酱，你对哪点更有印象？",
         [("她是迷雾森林的管理员", "r"), ("一本正经地介绍一个童话人物的感觉", "s")], "STORE"),
        ("豆豆台词", "玩完还记得豆豆，是什么让你记住他的？",
         [("路上讲的奇怪玩笑", "r"), ("他要找石中剑这件事", "s")], "CAVE STORE"),
    ]),
    ("逐关长进", "比较打通关卡、试出新的成长路线和账号进度。", [
        ("第一关过了", "第一次过第一关，哪一刻让你觉得有进展？",
         [("看到大地图又能继续走了", "q"), ("手已经记住点点怎么跳了", "t")], "ACH STORE"),
        ("法术成长", "回想学会新的元素能力，哪种收获更实在？",
         [("熟悉的那系又强了一点", "g"), ("有理由换另一套玩法了", "b")], "STORE ACH"),
        ("武器一路", "把剑刃或战斧一路练上去，最过瘾的是？",
         [("看强化一级一级积起来", "g"), ("发现两条路线选起来真不一样", "b")], "ACH TREE"),
    ]),
    ("手感和小玩具", "比较练手、谜题与休闲玩具带来的回味。", [
        ("黑白棋局", "从黑白棋盘那段出来，你记得更清楚的是？",
         [("自己怎么从格子边走过去", "t"), ("那堆棋子像摆在大舞台上", "a")], "CHESS"),
        ("音乐盒", "开过营地的音乐盒后，你最爱听哪种曲子？",
         [("一听就想起自己在哪一关的", "s"), ("没怎么留意过，慢慢听出来的", "w")], "NEWS"),
        ("躲不过的跳台", "普通关反复跳过同一段，哪件事更让你开心？",
         [("手终于记住怎么跳了", "t"), ("后来还看到旁边一条路", "w")], "STORE FOREST"),
    ]),
    ("回去再玩", "区分再次打开游戏的具体理由。", [
        ("清成就", "先通了几关，翻 Steam 成就列表时哪项让你想回去？",
         [("没练满的元素技能", "g"), ("还没打通的普通主线关", "q")], "ACH"),
        ("连战之后", "打过 Boss 连战，你最想和人说什么？",
         [("一口气过了多少场", "k"), ("哪只 Boss 的造型最奇怪", "a")], "NEWS STORE"),
        ("宝箱漏了", "点点有一关过了，玩完还在想它，通常为什么？",
         [("还有宝箱或支路没看", "c"), ("想知道故事里那人后来怎样", "s")], "STORE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'WAKANAS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'WAKANA_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里记录点点公主这趟冒险中让你愿意多花时间的事。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="talesofwakanasteam", title="哇咔纳传说", game_ids=["steam-2489950"],
    scope="2026年6月15日公开的 Steam Windows 正式单人版，兼顾已发布的本体营地、辅助设置、挑战及普通主线。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "主问题覆盖普通章节，营地后增功能、偏后谜题和 Boss 连战可换为更早或更常见的情境。",
        "将营地调整、屏幕震动开关、新宠物和音乐盒系于开发者已发布更新；公测预告和未完成路标不设题。",
        "官方中文哇咔纳传说，英文 Tales Of Wakana；官网可下载的同名 Demo 另外列出。",
    ],
    modes=[dict(id='default', label="哇咔纳传说 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
