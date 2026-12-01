from question_authoring import SIGNALS, pack


PREFIX = 'DG2221540'
MANUAL = 'https://dlassets-ssl.xboxlive.com/public/content/d61fbdfe-c184-4f9d-9c91-158a7b48a8d3/GameManual/326b47f0-1ce7-47ce-a16a-bdf4ac0ee0f5/en-SA/index.html'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Hidden Path PC 本体 Steam 中文商品', 'https://store.steampowered.com/app/221540/DG2_Defense_Grid_2/?l=schinese', 'developer', '简中 Windows 语言选项、本体二十个任务、关卡变化和故事。', '商店保留英文标题；不含初代或 VR。'),
    reference('BUILD', 'Windows public 22933020 公共记录', 'https://steamdb.info/app/221540/depots/', 'store_build_history', '2026-04-24 Steam public 构建。', '不把此构建自动解释为加入新玩法。'),
    reference('LAUNCH', '开发商支持与产品末次更新', 'https://www.hiddenpath.com/dg2/launcher/', 'developer', 'Windows 支持、2018 年最后一次产品更新、免费社区地图渠道。', '题目只要本地功能，不要求社区网站。'),
    reference('NEWS', 'Hidden Path Steam PC 更新公告', 'https://steamcommunity.com/app/221540/allnews/', 'developer', '2018 修复 PC 的倒带、任务结算、自定义关卡和 DG Architect。', '相关功能按 Windows 版。'),
    reference('RULES', '游戏发行手册', MANUAL, 'developer', '战役人物、任务选择、模式、核心图标、比分、结算、配置、存档和镜头。', '镜头、配置、计分规则与 PC 实玩交叉核实；不沿用手柄键。'),
    reference('MISSION', 'Steam PC 原篇玩家逐关实录', 'https://steamcommunity.com/id/nightbirdds/videos', 'firsthand_gameplay', 'Threshold、Supply and Demand、Overlook 的故事与难度标记。', '使用普通故事任务；不借用关卡打法。'),
    reference('CNMENU', '游侠 PC 简中界面上手记录', 'https://gl.ali213.net/html/2014-9/48917_3.html', 'firsthand_gameplay', '防御阵型2中文用名、章节选页、四档难度、帮助与录音机。', '仅采用实机界面和功能。'),
    reference('CNHUD', '游侠 PC HUD 和结算实机', 'https://gl.ali213.net/html/2014-9/48917_4.html', 'firsthand_gameplay', '左上资源与核心、上方波次、比分走势、指挥官与任务结算。', '不使用实际战术。'),
    reference('CONTROL', '游侠 PC 控制简中实测', 'https://gl.ali213.net/html/2014-9/48917.html', 'firsthand_gameplay', '键鼠镜头、核心路径图层、热图、回档和快进。', '不要求记具体键位。'),
    reference('MODES', 'Hidden Path 关卡奖牌 FAQ', 'https://www.hiddenpath.com/dg2/faq/', 'developer', 'Overlook 的故事和固定资源分别计奖牌，练习为独立模式。', 'PC 模式名称与 Steam 成就和玩家实机对照。'),
    reference('ACH', 'Steam PC 原版成就', 'https://steamcommunity.com/stats/DefenseGrid2/achievements', 'developer', '故事通关、奖牌、存档操作、长挑战和加速。', '不会强迫玩家追成就。'),
    reference('PCMODES', 'Steam PC 本体模式和成就实玩记录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=1125719356', 'firsthand_gameplay', '普通战役、练习、Grinder、Super Grinder 与有限数量的挑战。', '按已解锁的游戏菜单。'),
    reference('ITEM', 'Steam PC 游戏配件实玩记录及开发者回应', 'https://steamcommunity.com/sharedfiles/filedetails/?id=317480243', 'firsthand_gameplay', '关前选配件、结算随机奖励、配件分等级。', '不用具体武器配件或参数。'),
    reference('EDIT', 'Hidden Path DG Architect 实机地图教程', 'https://www.youtube.com/watch?v=QCA7kKpTGBg', 'developer', '官方 PC 编辑器地图清单、场景窗口和游戏内测试。', '本地创作才需安装单独的免费工具。'),
    reference('ART', 'Hidden Path DG Architect 美术实机教程', 'https://www.youtube.com/watch?v=ICFPE0hUTD0', 'developer', '开发者实作 DG2 地图。', '只用编辑器的视觉和预览能力。'),
    reference('EDITPC', 'Steam Windows DG Architect 玩家笔记', 'https://steamcommunity.com/sharedfiles/filedetails/?id=322352152', 'firsthand_gameplay', 'BlockWindow、预览镜头、环境音、保存后本地测试。', '不问上传、市场或联网分享。'),
    reference('DLC', '独立列出的 Defense Grid 2 Aftermath', 'https://store.steampowered.com/dlc/221540/', 'developer', '基地故事之后的另购追加内容。', '题库限本篇与免费本地工具。'),
]


SLOTS = [
    ('战役页去哪一关', '用本篇章节、难度和模式给短程目标。', [
        ('《供求关系》刚通关。你接着玩后面的故事关，还是回去把《临界点》的铜牌换成银牌？', 'RULES MISSION CNMENU',
         [('接新的故事关，看看下一张图长什么样', 'w'), ('回《临界点》，先拿到想要的奖牌', 'q')]),
        ('《远望者》（Overlook）的故事和固定资源模式都开了。今天只玩一局，你选哪个？', 'MISSION MODES CNMENU',
         [('打故事，想听完这一关的对话', 's'), ('打固定资源，试试换一套规则', 'i')]),
        ('一直用普通难度过故事关。进下一关前，你把难度调到困难，还是先用普通看新地图？', 'RULES CNMENU MISSION',
         [('调困难，想看看原来那套还能不能用', 'k'), ('留普通，先认清这关的地图', 'r')]),
    ]),
    ('换哪种单人挑战', '按固定预算、长局或练习的已解锁规则决定。', [
        ('已经知道故事关会陆续给资源。这次开局前，你选固定资源试一回，还是留在故事模式？', 'RULES MODES PCMODES',
         [('试固定资源，看看开局这笔账怎么花', 'q'), ('留故事模式，想顺着原来的节奏玩', 't')]),
        ('难得有一整段时间。你开一场 Grinder 长挑战，还是打两张还没拿奖牌的普通关？', 'ACH PCMODES RULES',
         [('开长挑战，今天正好可以把一局打完', 'p'), ('打两张普通关，多补几个进度', 'g')]),
        ('已经解锁练习模式和限塔数量挑战。你去练习确认刚弄懂的界面，还是直接开限塔挑战？', 'RULES MODES PCMODES',
         [('开练习，我想先看清每项设定', 'r'), ('开限塔挑战，我喜欢有明白的上限', 'k')]),
    ]),
    ('进关前的配置页', '看玩家愿意试新的道具、复用已有配置或先读道具。', [
        ('开任务前，塔配件页跳出刚拿到的新道具。你这局就换上，还是带原来那件去看陌生地图？', 'RULES ITEM CNHUD',
         [('换新道具，打过一局才知道值不值得留', 'i'), ('留原配件，地图已经够新了', 'r')]),
        ('同类塔配件有两个等级。你先看高等级的面板说明，还是用低等级的熟悉配件直接开局？', 'ITEM RULES',
         [('先读说明，确认差在什么地方', 'q'), ('用熟悉那件，今天更想往后玩', 'g')]),
        ('结算没掉你想要的新配件。你再玩一局喜欢的旧关碰碰运气，还是继续开新章节？', 'ITEM RULES CNMENU',
         [('重玩旧关，还想再拿一次结算奖励', 'p'), ('开下一章，配件等顺路再收', 'w')]),
    ]),
    ('保留这一局还是倒带', '用可回退检查点、暂退存档和终局前复盘。', [
        ('有一枚核心已经丢了，后面还有几波。你倒带回上一波，还是继续把这一局打到结算？', 'RULES CONTROL NEWS',
         [('回上一波，想看看能不能保住那一枚', 'q'), ('接着玩，想知道这个结果还能走多远', 'a')]),
        ('上一晚退出时留了半张图的进度。今天进这关，你接着玩，还是从头开一局？', 'RULES CONTROL NEWS',
         [('接原进度，舍不得昨天打过的部分', 't'), ('重开，想把开头错过的东西看清', 'y')]),
        ('连退一波仍没找到自己想改的地方。你再退到更早的检查点，还是按原速把后面看完？', 'RULES CONTROL PCMODES',
         [('再退几步，想看到最早从哪儿变了', 'q'), ('留在这一波，慢一点看看后面发生什么', 'p')]),
    ]),
    ('这关跑起来时看哪个面板', '在核心、镜头和任务舱等本体界面中选信息。', [
        ('几枚核心图标从蓝变黄。你先移镜头找回收中的核心，还是看波次条弄清后面还有多久？', 'RULES CNHUD CONTROL',
         [('移镜头，想看这几枚核心到底在哪', 'w'), ('看波次条，我想先知道这一关还剩多少', 'q')]),
        ('《供求关系》有几块高低不同的平台。你先拉高镜头看整体，还是转近看看各块怎么接在一起？', 'CONTROL RULES MISSION',
         [('拉到高处，先认全这一张图', 'b'), ('靠近换角度，想看明白几块地面怎么接', 'w')]),
        ('到了有移动平台的一关，指挥舱能看移动前后的图。你先预览，还是先看舱里剩余空格的统计？', 'RULES STEAM CNHUD',
         [('先对比两张图，想看看地图会变成什么样', 'i'), ('先看剩几格，手头多少地方可用比较要紧', 'r')]),
    ]),
    ('奖牌页还看什么', '选择即时比分快看、单关结算或成就进度。', [
        ('这一关刚到金牌线。结算时，你先翻得分曲线找变化最大的那段，还是带着金牌直接下一关？', 'RULES CNHUD ACH',
         [('翻得分曲线，想知道哪一段拉开了分数', 'q'), ('直接下一关，目标已经达到了', 'g')]),
        ('同一张图的故事有金牌，练习模式还没拿牌。你把时间用来开下一张图，还是补这块空白？', 'RULES MODES PCMODES',
         [('先去新图，想多看些地图', 'w'), ('补练习奖牌，想把这一行填完整', 'b')]),
        ('故事第一章的最后一关打完了。你先去看通关成就，还是留在结算页看自己的核心和资源余量？', 'ACH RULES CNHUD',
         [('先看通关成就，给这章做个收尾', 'g'), ('留下看这局数据，想弄明白多拿了什么', 'q')]),
    ]),
    ('收尾之后翻资料', '在本体自带的录音、百科和选项菜单中安排侧重。', [
        ('打完一章才发现漏听了几句对话。你去录音机听完，还是直接开下一张图？', 'CNMENU RULES MISSION',
         [('去录音机补上，想听清前因后果', 's'), ('直接开下一关，先看故事往哪儿走', 'w')]),
        ('序章结束后菜单里有百科和视频教程。你先查刚认不出的图标，还是去看一段完整的演示？', 'CNMENU RULES CNHUD',
         [('先查图标，今天就想弄懂这一个', 'q'), ('看一段演示，想知道几个面板怎么一起用', 'r')]),
        ('结尾总漏听角色说话。下一局前，你调高配音，还是用游戏里的录音机把上一段单独听一遍？', 'CNMENU RULES STEAM',
         [('调配音，之后要边打边听', 'y'), ('回录音机，只想把刚才那段补齐', 's')]),
    ]),
    ('自己做图或接着玩本体', '主问题覆盖故事章节，替换按已使用的本地编辑器。', [
        ('《远望者》故事已经玩过，下一章也开了。你去下一颗殖民星，还是回《远望者》打开路径图层认地图？', 'RULES STEAM MISSION CONTROL',
         [('去下一颗星，想看看新一章的场景', 'w'), ('回旧关，想弄清这里几块平台的连接', 'q')]),
        ('在 DG Architect 摆好了基本地块。你先用预览看游戏镜头下的样子，还是留在编辑窗口补装饰？', 'EDIT EDITPC ART',
         [('先预览，看看画面里真正能看见多少', 'r'), ('补装饰，我想让这张图多一点自己的味道', 'c')]),
        ('自制地图已经可以保存。你现在导出给自己试跑，还是先给场景选好环境音？', 'EDIT EDITPC NEWS',
         [('导出试跑，想知道在游戏里是不是顺畅', 'q'), ('先选环境音，地图的气氛还没定下来', 'c')]),
    ]),
    ('故事里哪一段留下来了', '回想开场、殖民地换章或录音里的游戏经历。', [
        ('想起从序章到《临界点》，你先想到新场地的样子，还是弗莱彻和其他人开始说话的声音？', 'RULES MISSION CNMENU',
         [('场地，我先记得画面和转动镜头时看到的东西', 'w'), ('角色说话，声音一听就知道故事开场了', 's')]),
        ('第一次翻到新殖民星的章节，你更记得地图列表变了，还是自己前一章的奖牌拿了几个？', 'RULES CNMENU ACH',
         [('地图列表，新章节一下看着就不一样', 'w'), ('奖牌，过到这儿时很想知道前面漏了什么', 'b')]),
        ('后来在录音机重听故事，你更记得角色之间的几句来回，还是自己终于把当时漏掉的情节接上？', 'CNMENU RULES',
         [('记得两人怎么说话，单独听才觉得挺有趣', 's'), ('记得情节接上了，顺着往下终于听懂了', 'q')]),
    ]),
    ('回想比分和核心', '用结算表现、核心图标和自我对照看重视的反馈。', [
        ('有一局最后一枚核心保了下来。你回想起来更记得守住的那个瞬间，还是结算时最后拿了什么牌？', 'RULES CNHUD ACH',
         [('那枚核心，左上还有图标时才松了口气', 'a'), ('奖牌，看到牌才觉得这一局有个结果', 'g')]),
        ('有一次分数超过自己预期。你印象更深的是上扬那一截曲线，还是一口气跨过奖牌线的结果？', 'RULES CNHUD',
         [('那截曲线，想看清分数究竟什么时候上去', 'q'), ('那条奖牌线，过了就知道目标拿到了', 'g')]),
        ('从左上角看着黄图标变回蓝色，你更记得等核心回来的那会儿，还是下次重开后一直没让它变黄？', 'RULES CNHUD CONTROL',
         [('等核心回来，知道来得及以后很开心', 'a'), ('重开后没变黄，看到自己少犯一次错很踏实', 'y')]),
    ]),
    ('把这一段玩快还是玩仔细', '回看本体加速、倒带和镜头变换带来的不同体验。', [
        ('Grinder 打到后段，你更记得开三倍速终于做完，还是关掉加速后有空看懂最后几波？', 'ACH PCMODES CONTROL',
         [('开三倍速收尾，连着玩完一整局特别舒坦', 'g'), ('切回原速，看清最后几波才觉得有意思', 'p')]),
        ('回档后终于改掉了一个失误。更让你满意的是不用从头再来，还是能对比检查点两次的不同结果？', 'RULES NEWS CONTROL',
         [('不用重来，前面做好的部分还能保留', 't'), ('看到两次的变化，自己知道以后该怎么选了', 'q')]),
        ('有张关卡第一次把镜头拉高才看全。这次体验你更记得新的全景，还是回到近景才发现细节？', 'RULES CONTROL STEAM',
         [('先记起全景，好几块地面终于能放进同一张图', 'b'), ('先记起近景，很多小地方从远处看不到', 'w')]),
    ]),
    ('碰到一条新规则之后', '以练习、配置和制图的已体验功能回顾玩家取向。', [
        ('《远望者》的固定资源模式玩过以后，你更记得一开局就看到整局预算，还是同地图换了规则的反差？', 'RULES MODES PCMODES MISSION',
         [('记得整局预算，第一次觉得账本也挺好玩', 'r'), ('记得规则反差，熟地图一下又有新鲜感', 'i')]),
        ('曾经给塔试过新配件。现在回想起来，你更记得拿到它那次的结算，还是带它去老地图试用的那一局？', 'ITEM RULES',
         [('结算，原本没想到这把能掉新东西', 'a'), ('试用，我想亲眼看看说明写的变化', 'i')]),
        ('用 DG Architect 做过图以后，你印象更深的是编辑器那张俯视图，还是从自定义关卡亲自进去看它？', 'EDIT ART EDITPC NEWS',
         [('俯视图，一块块摆好的地面看着很满意', 'c'), ('进关实看，第一次才觉得它像一张能玩的图', 'w')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        key = 'primary' if index == 0 else f'alt-{index}'
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《防御阵型2》本篇作答。未玩过对应挑战或本地编辑器时可以换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.defense-grid-2', '防御阵型2', ['steam-221540'],
    'Steam Windows DG2 本篇（public 22933020）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('主问题全部可用本篇，无初代、VR 或 Aftermath。',
           'Steam 商品标题沿用 DG2: Defense Grid 2，支持简中；《防御阵型2》为中文 PC 通行名。',
           'DG Architect 和本地自制图只作为体验过才回答的替换情境。',
           '2026 Steam 构建标识与开发者称最后产品更新为 2018 年是不同记录。'),
)]
