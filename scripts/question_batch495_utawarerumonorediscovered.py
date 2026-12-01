from question_authoring import SIGNALS, pack


PREFIX = "SHIRO495"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 正式简中商品、首发和演示", "https://store.steampowered.com/app/4264260/?l=schinese", "official_store", "原生 Windows、正式同名、中文、奥修特尔一行和大和", "不取其他组合包产品机制"),
    reference("AQUA", "AQUAPLUS 简中玩法与人物原始资料", "https://aquaplus.jp/uta/shiro/zhs.html", "official_documentation", "御触书、尤里的房间、重铸与投资、祠堂、原野、HALU/ABL/ATF、人物及大和剧情", "把系列前作的传送要求和各商店物料区别写清"),
    reference("PUBLISHER", "Shiravune 正式本体与剧本语言", "https://shiravune.com/archives/10610", "official_documentation", "当前正篇、角色、阿瓦什兰往事、白雾摇篮、文本和日语演出", "不使用前作或外传角色流程"),
    reference("PATCH", "正式 11 月 18 日更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1849827110422886", "official_documentation", "当前 ABL 和装备页等修复", "不再现修复问题"),
    reference("RESOURCE", "Steam 实玩记录的资料表入口", "https://steamcommunity.com/sharedfiles/filedetails/?id=3735607060", "firsthand_gameplay", "实测委托、场景地图、采集和成长", "只采用基础体验，跳过实战打法"),
    reference("FIRST", "原生 Windows 正式版前数章实录", "https://www.youtube.com/watch?v=-SrGb4InRkE", "firsthand_gameplay", "序章章节、城镇、一般委托与资源探索实机", "早期录制，更新以官方为准"),
    reference("BUILD", "Steam 默认正式分支", "https://steamdb.info/app/4264260/depots/", "community_reference", "Windows 公开 Build 26480743", "不由分支号猜具体操作"),
]


SLOTS = [
    ("御触书先看哪条", "初期委托和当地故事节奏", [
        ("刚到一座城，御触书上已经有委托。你先看哪一栏？", "AQUA RESOURCE",
         [("看看委托报酬能不能用上", "y"), ("看看是谁来求帮忙", "o")]),
        ("御触书上看中一条任务，得亲自去见委托人才算接下。现在先做什么？", "AQUA FIRST",
         [("去找那位委托人", "o"), ("先把要走的主线接上", "s")]),
        ("有条委托给的经验不错，城外也有没去过的一片地。现在你先做哪边？", "AQUA RESOURCE FIRST",
         [("办条委托，给队伍攒经验", "g"), ("跑城外那片地看看", "w")]),
    ]),
    ("出城后往哪走", "大和探索、移动和不同目标", [
        ("奥修特尔一行出了城，附近还有没看过的岔路。你想怎么走？", "AQUA FIRST",
         [("顺着岔路走一段", "w"), ("先沿主线的方向走", "q")]),
        ("现在能骑沃布塔尔，你更想怎么过这片原野？", "AQUA FIRST",
         [("骑着尽快到想去的地方", "f"), ("先慢慢走，看路边有什么", "w")]),
        ("已经来过的地点可以快速移动。你准备回城，怎么走？", "AQUA RESOURCE",
         [("用快速移动，直接回去", "q"), ("先走一段没逛完的原野再回", "w")]),
    ]),
    ("先留哪里当落脚点", "祠堂、补给和采集方向", [
        ("原野上见到一座追忆祠堂，路旁还有能拿的东西。你先点哪边？", "AQUA FIRST",
         [("先到祠堂把体力和原力补好", "y"), ("先过去看看那边能拿什么", "c")]),
        ("回程离城还远，队伍状态不满。附近有追忆祠堂，也能快速移回探过的地方。你选哪个？", "AQUA",
         [("去祠堂恢复完，再接着探索", "q"), ("快速回城顺便处理别的事", "y")]),
        ("发现一片没走过的地，手头又有委托要交。你把这段时间留给哪边？", "AQUA FIRST RESOURCE",
         [("先看新地上有什么", "w"), ("先回去交完手里的委托", "q")]),
    ]),
    ("钱和材料怎么分", "帝都投资、重铸与普通装备选择", [
        ("现用的装备还能重铸，钱包里也够买一件新的。你先花在哪？", "AQUA PATCH",
         [("重铸一直在用的那件", "t"), ("买一件装备空位能用的", "g")]),
        ("到帝都装备店能投资。素材只够先投一类，你怎么选？", "AQUA",
         [("投队伍眼下最缺的一类", "y"), ("投一类喜欢、想看它后面卖什么的", "i")]),
        ("在帝都同时能给装备店投资、去杂货店照看 HALU，两边用的素材不同。你先去哪边？", "AQUA",
         [("先去装备店扩一类货", "y"), ("先看看 HALU 有什么能升级", "b")]),
    ]),
    ("队伍之外还有个 HALU", "虚构玩偶属性和独有界面", [
        ("修娘身边的 HALU 能在帝都杂货店强化。你想到它的菜单会先看哪里？", "AQUA",
         [("看能把已有功能提升到哪", "t"), ("找有没有没解锁过的功能", "i")]),
        ("在菜单里看到 HALU 的一个新 ATF 机体。接下来你会怎么处理？", "AQUA PATCH",
         [("先了解新机体有哪些特征", "p"), ("暂时留着能用顺手的一型", "t")]),
        ("路上有空整理东西，你会先开哪张面板？", "AQUA PATCH",
         [("翻同伴的装备，看谁还缺一件", "y"), ("看 HALU 强化还差哪些材料", "g")]),
    ]),
    ("任务回城后", "专属领取、地方交流和收集", [
        ("已经有一条委托完成，眼前还可以去探索。你现在先干嘛？", "AQUA RESOURCE FIRST",
         [("回城交了，再看看能接什么", "q"), ("就往地图没走过的地方去一趟", "w")]),
        ("委托做够了，尤里房间的俸禄能领。帝都也还有安排没做完。你先去哪边？", "AQUA PATCH",
         [("先去奥修特尔邸见尤里", "o"), ("先把眼下已经在办的事做完", "q")]),
        ("两条来得及办的委托，一件主要给物品，一件给更多经验。你先按什么挑？", "AQUA RESOURCE",
         [("挑得到想要物品的那条", "c"), ("挑能让队伍早些成长的那条", "g")]),
    ]),
    ("把菜单能用的都看清", "设定、装备调整和机关名称", [
        ("整装时，菜单里能看同伴的装备，也能看各自招式的说明。你先翻哪边？", "AQUA PATCH FIRST",
         [("先看装备有没有没填的地方", "y"), ("先读招式跟别人有什么不同", "p")]),
        ("ABL 上刚看到新功能可以用光子胶囊开，手里只想先给一项。你更偏向什么？", "AQUA PATCH",
         [("选现在组队就用得上的", "q"), ("选一个没试过的功能", "i")]),
        ("ABL 的“华丽装扮”能让同伴多装一个饰品。你刚够资源，先开什么？", "AQUA",
         [("先开华丽装扮改配饰", "b"), ("留着胶囊考虑其他功能", "y")]),
    ]),
    ("眼前这段和附近有没有别的", "额外探索、收尾、直接接下一章", [
        ("一段城里的故事刚结束，下一步已经有去向。你一般怎么接？", "STORE FIRST AQUA",
         [("沿下一步的剧情继续走", "s"), ("先翻城里的御触书", "o")]),
        ("原野上显示还没完成这个领域。现在你也能转去别处。你会怎么选？", "AQUA RESOURCE",
         [("在附近把这一片的事做完", "k"), ("先走，我想看看新地方", "w")]),
        ("刚找到可以补给的追忆祠堂，眼下也需要从菜单整理进度。你先做什么？", "AQUA FIRST",
         [("走去祠堂，把状态补起来", "q"), ("先看看现有的装备和道具", "y")]),
    ]),
    ("熟面孔一起上路", "回顾同伴的关系和新篇开头", [
        ("这趟大和的旅途开场，奥修特尔几个旧同伴再出现。你最先被什么吸引？", "AQUA PUBLISHER STORE",
         [("几个人同路一路说话的感觉", "o"), ("他们刚重逢，大和又出了什么事", "s")]),
        ("刚看到修娘身边会说话的 HALU 时，你更先记住了什么？", "AQUA FIRST",
         [("一个玩偶会自己说话", "i"), ("它和修娘像早就熟透的关系", "o")]),
        ("奥修特尔、御雷、宗近和修娘同场时，你更留心什么？", "AQUA PUBLISHER",
         [("每个人说话和做事不一样", "o"), ("他们上一段旧事如何带进新故事", "s")]),
    ]),
    ("城和野怎么记住", "普通可见画面与本作专属移动", [
        ("最早在帝都外跑起来时，你更容易记住什么？", "AQUA FIRST",
         [("从城里到原野看到的景", "a"), ("能把见过的地点慢慢认熟", "w")]),
        ("找到第一座追忆祠堂，什么让你对它有印象？", "AQUA",
         [("这地方的神兽努克布置", "a"), ("进迷宫时总算有个能补好的点", "h")]),
        ("骑过沃布塔尔之后，你更在乎这一点的哪部分？", "AQUA FIRST",
         [("原野能更快跑过去", "f"), ("骑着走时又看见一些地形细节", "w")]),
    ]),
    ("成长从哪里最看得见", "回顾大和独有功能或委托结果", [
        ("御触书第一次让你办成一件事后，你最喜欢哪种反馈？", "AQUA RESOURCE",
         [("别人的一桩麻烦解决了", "o"), ("经验和奖励一起结上了", "g")]),
        ("帝都的装备店投完一次以后，你多看哪边？", "AQUA",
         [("这次新出现了哪些货", "c"), ("这项投资能改变谁的配装", "b")]),
        ("游戏第一次展示 HALU 的新变化，你更想接着看哪里？", "AQUA PATCH",
         [("这次调整后界面上能用什么", "b"), ("它在修娘故事里后来怎样", "s")]),
    ]),
    ("把哪一段留给故事", "回顾配音、白雾剧情和基本城镇", [
        ("回想游戏头几幕，最容易想起哪一种画面？", "PUBLISHER STORE FIRST",
         [("大和街上和原野的几个地方", "a"), ("奥修特尔一行重新上路那段", "s")]),
        ("如果给没玩过的人看一会儿，会先打开哪块？", "AQUA STORE",
         [("给他看看我常接委托的城", "r"), ("回忆一段角色配音和神情", "a")]),
        ("故事里白雾缭绕的摇篮被提起时，哪点更让你想追下去？", "AQUA PUBLISHER",
         [("那段画面把气氛留下来了", "a"), ("它会怎么和大和那边接上", "p")]),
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
            'interpretation_boundary': "采用《循白之证》内已发布的奥修特尔等人相会、御触书、尤里的房间、完全恢复用的追忆祠堂、随处快速移动、投资和 HALU 面板。以本 App 核定，不关联《黑白莫比乌斯》在同一套装的另一产品，也不写真实军事或装备操作。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.utawarerumono-past-and-present-rediscovered", "传颂之物 循白之证", ["steam-4264260"],
    "Steam 4264260《传颂之物 循白之证》（Utawarerumono: Past and Present Rediscovered／うたわれるもの 白への道標），AQUAPLUS、DMM GAMES、Shiravune 原生 Windows Steam 正式中文本体。Steam 按当地列 2026-05-27，AQUAPLUS 亚洲官方列 05-28；公开 2026-11-18 更新 Build 26480743。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("实机叙事与角色词按 AQUAPLUS 简体中文专题。数值、限时门槛和具体抽取结果不入题。",
           "前三组适用全体早期主线玩家，此后每个菜单或后段题位提供日常可换场景。",),
)]
