"""Cronos: The New Dawn, Steam PC base game (2101960)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('CR316_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 简体中文页：时间旅者：重生曙光',
            'https://store.steampowered.com/app/2101960/Cronos_The_New_Dawn/?l=schinese', 'official_product',
            '2025 Windows 正式版、简中标题和故事背景|单人时间旅行',
            '采用标准版本体。'),
    _source('GAME', 'Bloober 官方网站：旅者、时间裂隙与波兰',
            'https://cronosnewdawn.com/', 'official_product',
            '东欧建筑、未来到 1980 年代波兰的时空穿越|角色和旅者设备',
            '只写本体中的虚构情节。'),
    _source('CREATIVE', '游戏主创采访：新胡塔场景的创作',
            'https://www.techradar.com/gaming/bloober-team-cronos-interview-preview-gamescom-2025',
            'firsthand_gameplay_reference', '编剧 Grzegorz Like 谈新胡塔、个人记忆和场景',
            '用主创本人言论确认场景美术参考。'),
    _source('PHOTO', 'Bloober PC 免费拍照模式官方更新',
            'https://www.blooberteam.com/news/2026/10/27/cronos-the-new-dawn-gets-photo-mode-free-for-every-player-just-in-time-for-halloween',
            'official_update', '2026 年 10 月拍照、镜头设置与跳过过场', '仅用于更新后的电脑版本。'),
    _source('LENS', 'Bloober 拍照指南：视点和画面大小',
            'https://cronosnewdawn.com/Cronos_PhotoMode-Guide.pdf#page=7', 'official_manual',
            '视角变化、仰拍和俯拍|构图里的角色和尺度', '不假设可调任何游戏物件。'),
    _source('CATPHOTO', 'Bloober 本体拍照功能实证：猫',
            'https://www.blooberteam.com/news/2026/10/30/yaq56gnwcas6hidqz4ika22zkifiup',
            'official_product', '用游戏内相机拍猫、旅者与城市场景', '拍照功能适用，活动规则与题目无关。'),
    _source('DIVER', 'Bloober 时空潜游免费难度公告',
            'https://www.blooberteam.com/news/2026/2/13/cronos-the-new-dawn-launches-a-new-difficulty-mode-the-temporal-diver',
            'official_update', '2026 年推出更宽松的 Temporal Diver 难度', '只问开新流程的选择。'),
    _source('COLLECT', 'PowerPyx 同版本逐场景实玩：猫、日志、核心',
            'https://www.powerpyx.com/cronos-the-new-dawn-all-collectible-locations-guide/',
            'firsthand_gameplay_reference', '花店、D-3 区、A 站、炼钢厂、牛奶吧、B 站、修道院与钟楼的道具和路线',
            '不借用解谜步骤、武器或伤害细节。'),
    _source('CN', 'Steam 简中本体实玩记录和截图',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=3562419468',
            'firsthand_gameplay_reference', '简中猫名、潜游点、时间异场、核心、旅行日志、灵髓及结局',
            '只采用游戏内名称和安全情节。'),
    _source('RUN', 'Steam PC 本体收藏实录',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=3566820801',
            'firsthand_gameplay_reference', 'A 站席娜蒙 00:13:25、餐厅 00:27:53 及其他本体道具、猫、旅行日志',
            '不采用 DLC。'),
    _source('END', 'PowerPyx 本体多结局和新游戏＋实玩记录',
            'https://www.powerpyx.com/cronos-the-new-dawn-trophy-guide-roadmap/',
            'firsthand_gameplay_reference', '第一次通关可选两支结局|新游戏＋、原故事路线和新增分支|选取虚构记忆',
            '仅写游戏结局、收藏和路线，省略有害程序。'),
    _source('ACH', 'Steam 本体成就记录',
            'https://steamcommunity.com/achievements/2101960', 'official_product',
            '找猫、漫画、旅行日志|马尔泽克和第三结局成就',
            '只用正篇成就。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['CR316_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam 本体玩过的情节和更新作答。没体验过可以换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'cronosnewdawnpc316', '时间旅者：重生曙光', ['steam-2101960'],
    'Bloober Team 的 Cronos: The New Dawn，2025 年 Steam Windows 本体及免费更新。',
    [
        _slot(1, '路线重新打开时', '观察按目标走或停留确认环境细节。', [
            ('A站电车通电，侧屋开放', 'A站电车能开了，对面房间也开了。你会先上车，还是进去看看？', 'PC COLLECT CN',
             [('先上车，跟着目标去炼钢厂', 'g'), ('先进去看看新开的房间', 'w')]),
            ('D-3区时间异场升起桥', 'D-3区的时间异场把桥升起来了。你想先回对面看看，还是往住宅楼走？', 'GAME COLLECT CN',
             [('先试试刚升起的桥能连到哪里', 'p'), ('往住宅楼走，先找潜游点', 'g')]),
            ('餐厅的二楼时间异场', '餐厅里，时间异场已经打开下楼的路。你想接着下去，还是再看看二楼对面？', 'COLLECT CN',
             [('到楼下，先把当前目标做完', 'g'), ('看看异场还有什么变化，去二楼另一边', 'w')]),
        ]),
        _slot(2, '先做事还是先看记录', '比较听故事、管理物品和沿当前目标走。', [
            ('D-3图书馆漫画与日志', '图书馆长桌上有漫画，后面的柜台有《跨越时空》。你先看哪个？', 'COLLECT CN RUN',
             [('去柜台，先看看日志讲的穿越', 's'), ('先拿漫画，想把这套慢慢找齐', 'c')]),
            ('维修间两样可做', '从B站坐电车到了修道院附近，维修间有日志和核心。你会先拿哪个？', 'CN COLLECT',
             [('先听《隐匿的存在》那条记录', 's'), ('先拿核心，看看能加什么', 'b')]),
            ('花店后第一次看到战略建议', '路过破花店，在后面看到《战略建议》。你要原地听完，还是接着找前任旅者？', 'COLLECT CN',
             [('停一下，先把这段日志听完', 's'), ('先往前找旅者，看到下一段再说', 'g')]),
        ]),
        _slot(3, '会不会追着猫绕路', '区分照顾动物、找意外收获和按当前目标行进。', [
            ('住宅区的卡罗尔跑向公园', '在去找爱德华的路上，卡罗尔往小公园跑了。你会跟过去看看吗？', 'CN COLLECT RUN',
             [('跟过去，看看它最后停在哪儿', 'h'), ('先去避难所，接着追主线', 'g')]),
            ('炼钢厂的引力岔路下方', '炼钢厂学会用引力靴后，支路能回地面。你会去看梅林，还是先找工头办公室？', 'COLLECT CN',
             [('去地面看看梅林，顺便逛那排屋', 'h'), ('先找工头办公室，想知道这段结果', 's')]),
            ('B站印蒂亚先透窗出现', 'B站存档点附近先看见了印蒂亚，却过不去。接下来你会留意什么？', 'COLLECT CN RUN',
             [('接着找能绕到猫跟前的路', 'w'), ('记住这里，先去做电车目标', 'g')]),
        ]),
        _slot(4, '手上收藏物先怎么处理', '观察要收藏、积累资源还是验证新内容。', [
            ('破旧电车里的摄像机', '炼钢厂外的废电车里捡到摄像机。回到工作站，你会拿它换能量吗？', 'COLLECT CN RUN END',
             [('会，想给装备添点能量', 'b'), ('先放着，手里还留得出位置', 'c')]),
            ('A站第一台发电机附近漫画', 'A站第一台发电机已经亮了。去下一台前，你还想去拿岔路里的漫画吗？', 'CN COLLECT',
             [('想，把这一带能找的漫画先拿齐', 'c'), ('先开另一台发电机，把电车送上路', 'g')]),
            ('猫印蒂亚给了玩具店钥匙', '印蒂亚给了玩具店钥匙。你会先回玩具店，还是接着找B站第二台发电机？', 'CN COLLECT',
             [('先回玩具店，看看新开的是哪间屋', 'w'), ('先给电车恢复供电，再决定回不回', 'g')]),
        ]),
        _slot(5, '故事里听谁的', '观察依照原目标、照顾关系或整理来历的偏好。', [
            ('工头办公室的巴里卡兄弟', '工头办公室里，巴里卡兄弟只能选一位。你选原来要找的亚瑟，还是加布里奥？', 'END CN COLLECT',
             [('选亚瑟，按这一程原有的目标走', 'g'), ('选加布里奥，愿意听这一家人的选择', 'r')]),
            ('电车上的莉迪亚记录', 'A站电车里遇到莉迪亚的线索。你会先查她是谁，还是直接下车去炼钢厂？', 'CN COLLECT',
             [('留一下，先看看莉迪亚这段经历', 's'), ('先下车，推进已经接到的目标', 'g')]),
            ('修道院最后一个马尔泽克记录', '修道院找到了第三位马尔泽克。灵髓已满，你愿意腾一格，把这家人的记录凑齐吗？', 'END CN COLLECT ACH',
             [('愿意，想看看这三人的经历能不能连起来', 'r'), ('保留现在选的记录，接着走这一程', 'y')]),
        ]),
        _slot(6, '回终端后先去哪儿', '区分照顾熟悉角色、推进和听片段。', [
            ('圣诞树小屋里的旧日志', '从炼钢厂回终端，你在圣诞树旁看到新的旅行日志。你会先听完，还是直接出门？', 'COLLECT CN RUN',
             [('先听《来自远方的声音》', 's'), ('先去餐厅一带继续做任务', 'g')]),
            ('牛奶吧里的时光飞逝', '回到终端附近的牛奶吧，桌上有《时光飞逝》。你想留下来听，还是去找B站电车？', 'COLLECT CN',
             [('留下听一会儿，看牛奶吧这段故事', 's'), ('去找B站电车，先把这趟往前走', 'g')]),
            ('晚期终端，守望者前另一条走廊', '最后几次回终端，前面是守望者的房间，边上还有条走廊。你先朝哪边去？', 'COLLECT CN',
             [('先去找守望者，接着听主线', 's'), ('先看看另一条走廊里有什么', 'w')]),
        ]),
        _slot(7, '想留一张怎样的游戏照片', '通过拍照选项区分建筑、人物和惊喜时刻。', [
            ('新胡塔楼群的宽与近', '开拍照模式站在新胡塔风格的公寓间，你想把楼群全拍进去，还是近拍旅者？', 'PHOTO LENS GAME CREATIVE',
             [('拉远一点，让整排公寓入镜', 'a'), ('镜头留近，想看清旅者装备的细节', 'r')]),
            ('车站小屋圣诞树与猫', '打过拍照更新后，终端小屋里的圣诞树和猫都在。你想拍哪样？', 'PHOTO CATPHOTO CN',
             [('镜头对着猫，留住这次见面', 'h'), ('把圣诞树和屋里的布置拍下来', 'a')]),
            ('炼钢厂高墙拍摄角度', '炼钢厂里用拍照模式，人在高墙前显得很小。你想保留这个角度吗？', 'PHOTO LENS CREATIVE COLLECT',
             [('保留，想拍出人和大楼的比例', 'a'), ('抬高镜头，看看厂房从上面是什么样', 'w')]),
        ]),
        _slot(8, '一周目以后如何继续', '区分从旧进度补看、重新探索和挑战设置。', [
            ('想看未选的一周目结尾', '一周目刚结束，你想读回最后的存档看看另一个结局，还是开新游戏＋？', 'END ACH',
             [('读回去，把没选的那个结尾看了', 's'), ('开新游戏＋，直接从头探索一遍', 'w')]),
            ('二周目跳过或重看过场', '更新后重玩，炼钢厂那段已看过的过场能跳。你还会看完吗？', 'PHOTO END COLLECT',
             [('会，再听听巴里卡兄弟当时怎么说', 's'), ('跳过，先去做这次还没做完的收藏', 'c')]),
            ('想重走D-3区时的难度', '重新开档想看D-3区的细节，你会用时空潜游难度，还是留在普通难度？', 'DIVER PC CN',
             [('用时空潜游，慢慢看街区和日志', 'w'), ('留在普通，想再试试熟悉的节奏', 't')]),
        ]),
        _slot(9, '最想再见哪个场面', '区分建筑场景、人物叙事与动作反馈。', [
            ('波兰日常与未来的家具', '穿越前后都有波兰街区。你最想回看的是以前的日常，还是未来里留下的旧物？', 'GAME CREATIVE',
             [('想回看过去人们还在时的街区', 's'), ('想看未来里同类房间还剩下些什么', 'w')]),
            ('引力靴后的城市视角', '拿到引力靴往外走那段，你更记得第一次换方向，还是第一次从高处看到街区？', 'COLLECT CN GAME',
             [('记得第一次在不同方向的落点间跳转', 't'), ('记得从新角度看到公寓排开的样子', 'a')]),
            ('修道院广场的两种痕迹', '走过修道院广场后，你更记得旧铺子的样子，还是那一带找到的线索？', 'COLLECT CN',
             [('记得广场边的宗教用品店', 'a'), ('记得神父办公室里查到的东西', 's')]),
        ]),
        _slot(10, '想记住东西还是记住场面', '分辨收藏、安静相处和日常物件的吸引力。', [
            ('终端见到找过的猫', '后来回终端看见找过的猫，你最享受的是补齐名单，还是回屋见到它们？', 'COLLECT CN ACH',
             [('最想把每只猫都找齐', 'c'), ('最喜欢回到屋里发现它们都在', 'h')]),
            ('纸漫画与旅行日志并列', '回想你收过的旅行日志和漫画，哪一类你更愿意回头补齐？', 'CN COLLECT ACH',
             [('旅行日志，想把前后发生的事接上', 's'), ('漫画，想收完能找到的整套', 'c')]),
            ('牛奶吧的桌椅和旧生活', '再次想起终端边的牛奶吧，你更记得那一排旧桌椅，还是桌上的那段日志？', 'COLLECT CN CREATIVE',
             [('旧桌椅和店里像是停在以前的样子', 'a'), ('那条《时光飞逝》留下的想法', 's')]),
        ]),
        _slot(11, '哪种选择让你多想一会儿', '区分人物、路线和对故事结果的关注。', [
            ('回看巴里卡两兄弟', '后来回想炼钢厂的那次选择，你更牵挂兄弟俩，还是更好奇另一支故事？', 'END CN',
             [('想的是巴里卡兄弟当时的心情', 'r'), ('更想知道换个人会带来什么变化', 'p')]),
            ('爱德华段落的避难所', '找到爱德华那一段，你更记得他本人，还是一路经过的住宅区？', 'GAME CN COLLECT',
             [('记住爱德华这位过去的人', 'r'), ('记住前哨站、住宅和公园怎么连在一起', 'w')]),
            ('新游戏＋里才有的收尾', '如果你已见过新游戏＋的第三个结尾，最在意的是沃罗妮卡，还是终于出现的新走向？', 'END ACH CN',
             [('关心沃罗妮卡最后能过怎样的生活', 'r'), ('更在意时间线终于有个不同去处', 'p')]),
        ]),
        _slot(12, '再带别人看哪一段', '观察侧重场景、收集和故事收束。', [
            ('重返B站看小店和电车', '如果只带朋友看B站一段，你会挑电子用品店和玩具店，还是通了电的月台？', 'COLLECT CN',
             [('看小店，想给他们看看这里能找到什么', 'c'), ('看月台，想给他们看看电车终于能开的样子', 'g')]),
            ('大片厂房和废弃电车的镜头', '炼钢厂附近，你更想留下大厂房的一张照片，还是废电车里那些旧东西的印象？', 'CREATIVE COLLECT LENS PHOTO',
             [('留下大厂房的照片', 'a'), ('记住废电车里那些捡得到的老东西', 'c')]),
            ('前往钟楼时最后一份记录', '前往钟楼那段，你更记得刚出发时的旅行日志，还是最后抵达的感觉？', 'COLLECT CN END',
             [('《纠正错误》让我回想起前面的事', 's'), ('更记得自己终于来到钟楼的那一刻', 'g')]),
        ]),
    ],
)]
