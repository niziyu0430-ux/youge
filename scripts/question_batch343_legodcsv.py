"""Original LEGO DC Super-Villains Windows Steam questionnaire."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/829110/LEGO_DC_SuperVillains/?cc=fr&l=schinese'
SUPPORT = 'https://legogamessupport.wbgames.com/hc/en-us/articles/360001995648-LEGO-DC-Super-Villains-Quick-Start-Guide'
MANUAL = 'https://www.feralinteractive.com/en/manuals/legodcsupervillains/latest/steam/'
GUIDE = 'https://steamcommunity.com/sharedfiles/filedetails/?id=3436131981'
ACHIEVEMENTS = 'https://steamcommunity.com/achievements/829110'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'LEGODCSV_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam · LEGO DC Super-Villains Windows',
           STEAM, '2018-10-16 PC 独立本体；同屏合作；简中店面文案使用 LEGO DC 超级反派。中文玩家评测超过 50，界面支持繁中。',
           '题库只用本体内容、同屏和内置菜单，不使用外部网络或 DLC；Steam未列简中游戏内语言。', 'official_store'),
    source('CREATE', 'WB Games · Rookie 自创与再次定制', SUPPORT,
           '开档创建自定义人物；两关之间在枢纽可从暂停菜单进入 Go to Customizer，改变已经开放的外观。',
           '自创角色只在本作当主角，不混其他乐高游戏；不假定可在任意故事片段打开定制。', 'official_support'),
    source('SWITCH', 'WB Games · 角色提示、车辆与地图', SUPPORT,
           '官方指引确认按屏幕角色图标切换角色，绿色积木线和紫色地图标记指向下一目标，能使用开放世界的游戏载具。',
           '只问虚构人物切换和画面路线，不涉及真实驾驶或外用技能。', 'official_support'),
    source('PHOTO', '移植发行商正式手册 · 手机自拍和提示', MANUAL,
           '可用游戏角色的手机照片模式、构图距离与滤镜；小丑和哈莉可在适用标记处涂鸦并自拍；Johnny DC 可提示。',
           '只采用可与 Windows 一致核对的菜单，不用 Mac 的按键和主机平台动作，也不涉及现实涂写。', 'official_support'),
    source('COLLECT', '移植发行商正式手册 · 小套件、红砖、真反派', MANUAL,
           '每个正式故事关五件小套件；部分需自由游玩。红砖在 Extras 可启用视觉等效果；积木条满解锁 True Villain。',
           '只核相关界面和效果，不用数值交易、秘籍或混淆小套件和金砖。', 'official_support'),
    source('HUB', 'DC 官方 · 哥谭、大都会与斯莫维尔',
           'https://www.dc.com/games/lego-dc-super-villains-2018',
           'Rookie 与反派们探索哥谭、大都会、斯莫维尔等 DC 场景，揭露来自平行世界的正义集团。',
           '只问游戏地图、对白和虚构动作，DLC 地点及外部内容排除。', 'official_product'),
    source('QUEST', 'WB、TT Games 上市通稿 · 开放世界和任务',
           'https://www.webwire.com/ViewPressRel.asp?aId=230198',
           '可在故事关以外跑任务、解游戏谜题、玩小游戏、收角色和改变 Rookie，支持另外一名玩家加入。',
           '该合作题仅取 Steam 本地；不要求额外角色包。', 'publisher_press'),
    source('PC', 'PC 长流程 · 本体故事关',
           'https://www.youtube.com/watch?v=iHppGfjCDy4',
           '00:00:00 新人上路（New Kid on the Block），00:23:08 恶人好时光（It’s Good to Be Bad），后续含阿卡姆、对付海王一关和 Apokolips。',
           '用场景中文说明随英文关名辨认，题面没有临时演出选择或非本体关。', 'firsthand'),
    source('INTRO', '原版实录 · Stryker 岛、钟楼及自创角色',
           'https://www.youtube.com/watch?v=kKDqKIzftPo',
           '首关从 Stryker 岛和角色编辑入场，成员含 Rookie、Lex、Harley 和小丑，后半有哥谭钟楼。',
           '只核与 PC 一致的章节场景，非本人实际无条件跨图。', 'firsthand'),
    source('FREE', 'Windows Steam 实机资料 · 自由游玩与角色格',
           GUIDE,
           '含首关故事和自由游玩、第二关前小丑卡车、自由游玩角色格与第五关 Arkham 的收集。',
           '只问角色动作、空间或未收物品，不教固定关卡解法。', 'firsthand'),
    source('RED', 'Windows Steam 实机资料 · 红砖已实现效果', GUIDE,
           '本体首关可获 Helium Mode，第二关有 Paint Splat Footprints；可在 Extras 打开已获得的声音和脚印效果。',
           '效果限虚构画面与声音；不提解锁地点答案、倍数或收费。', 'firsthand'),
    source('MAP', 'Windows Steam 实机资料 · Amusement Mile、大都会和天启星', GUIDE,
           '哥谭游乐区有游戏设施，大都会可搭单轨列车，Apokolips 有独立开放区域和小游戏。',
           '在本人打开过的地图和可用接入方式内作答，无开车步骤。', 'firsthand'),
    source('ACH', 'Steam 成就 · 本体章节、金砖与角色', ACHIEVEMENTS,
           '包含开档捏人、Gridlocked、Sea-king Trouble、Apokolips, Wow! 等独立本体成就。',
           'Steam 成就同时含 DLC，题库只取这些已证实的本体章节。', 'official_store'),
    source('TRAILER', 'Warner Bros. · 本体预告与正义集团',
           'https://www.youtube.com/watch?v=SCqlBODS-jk',
           '原版故事中正义联盟消失，代班的是另一世界的 Justice Syndicate；自创反派和毁灭军团发现疑点。',
           '只采用这部 2018 剧情材料；不借用新蝙蝠侠游戏及电影扩展。'),
]


GROUPS = [
    ('新人第一次出场', '用三种真正可见的定制起点和存档决定比较取舍。', [
        ('预设或自己从头搭', 'Rookie 第一次出场前，先挑现成的外观进去，还是从零拼一个？',
         [('先挑预设，想早点看看新人跟大家怎么见面', 'f'), ('自己拼，想让新人一出现就能认出来', 'creative_edit_trial')], 'CREATE INTRO'),
        ('头部还是衣服', '捏人页面已经选了大致配色。你先改脸和头发，还是先定衣服？',
         [('先定脸，想看过场拉近以后那张脸像什么样', 'a'), ('先定衣服，想让连远处的小人轮廓也好认', 'creative_edit_trial')], 'CREATE PC'),
        ('枢纽重改或接故事', '两关之间开着地图，Rookie 的新部件也拿到了。你先去编辑器，还是继续故事？',
         [('去编辑器，想试试新部件放在现有外观上合不合', 'creative_edit_trial'), ('接故事，想先看看小队接下来要去哪儿', 'f')], 'CREATE HUB'),
    ]),
    ('枢纽里往哪走', '在三组开放地图与官方 UI 中做明确的下一步决定。', [
        ('绿积木路标或哥谭支线', '哥谭的绿色积木线已经指向下一关。你跟过去，还是拐去游乐区看看？',
         [('跟过去，想趁还记得前情把下一关接上', 'f'), ('逛游乐区，想看看标记之外还开了什么', 'i')], 'SWITCH MAP'),
        ('单轨车和街道', '大都会有单轨列车。时间够逛一点，你是搭一段车看景，还是沿街走？',
         [('搭一段，看熟地方从车里经过是什么样', 'a'), ('沿街走，想在一路上看到路口还能往哪拐', 'i')], 'HUB MAP'),
        ('斯莫维尔或天启星', '两个地方都已经开了。今天想回斯莫维尔跑支线，还是去天启星找一个新标记？',
         [('回斯莫维尔，想给已经接过的一件事收尾', 'f'), ('去天启星，想看看新标记为什么在那儿', 'i')], 'HUB QUEST MAP'),
    ]),
    ('半路换不换角色', '使用正式游戏切人提示、角色格和本体人物。', [
        ('还想控制 Rookie 或点角色提示', '关卡弹出了另一位角色的图标。你会现在切过去，还是先用 Rookie 看完眼前这块？',
         [('切过去，想知道游戏为何在这里点他的名', 'navigation_information_review'), ('先看一圈，想自己看看还有哪些东西能碰', 'i')], 'SWITCH CREATE'),
        ('已熟悉的小丑或哈莉', '自由游玩来到涂鸦点。小丑和哈莉都能用，你想让谁来画？',
         [('小丑，想把记得的那张涂鸦再看一遍', 'p'), ('哈莉，想看看同一个位置换人以后留下什么', 'creative_edit_trial')], 'PHOTO FREE INTRO'),
        ('看角色列表或进去试', '角色格新开了几个头像。你会先翻一遍能力，还是选一个直接拿去大都会走两步？',
         [('先翻，想认清哪位能碰以前打不开的机关', 'navigation_information_review'), ('直接去走，想在现在这张图上试出有什么不同', 'creative_edit_trial')], 'FREE HUB'),
    ]),
    ('自由游玩回去补什么', '采用真实关卡初次通过后开放的收集目标。', [
        ('钟楼红砖或小套件', '首关钟楼你已重开自由游玩。还少一块红砖和一件小套件，你先找哪样？',
         [('找红砖，想试试它开出的是哪种效果', 'creative_edit_trial'), ('找小套件，想把这一关空着的那格补上', 'f')], 'INTRO FREE COLLECT'),
        ('阿卡姆或第二关', '阿卡姆的关卡和第二关都能回去补。你想先找阿卡姆的小套件，还是回第二关看漏掉的道具？',
         [('先去阿卡姆，想给已经快补全的一关收尾', 'f'), ('先回第二关，想认出最初路过没看清的东西', 'i')], 'FREE PC COLLECT'),
        ('关内积木条或开放世界角色', '同一存档有一关还没到真反派，大地图也有新角色任务。现在只够做一项，你选哪个？',
         [('回关卡补积木条，想看这一关能不能够到目标', 't'), ('做新角色任务，想看看跑完会多出谁', 'i')], 'COLLECT QUEST'),
    ]),
    ('道具效果和拍照', '结合两块原版红砖、游戏相机和路上可见效果。', [
        ('氦气音效或角色原声', '重玩首关时，氦气模式已经可以打开。你想试试怪声，还是留着角色原声？',
         [('试怪声，想看看熟角色变了声音有多不一样', 'creative_edit_trial'), ('留原声，想照记得的样子再玩一遍', 'a')], 'RED INTRO COLLECT'),
        ('彩色脚印或街道原样', '彩色脚印红砖已经可用。下次去哥谭，你会开着看脚印，还是关掉留出原来的街景？',
         [('打开，想找块地看看一路会留下什么颜色', 'creative_edit_trial'), ('关掉，想先认清原来那些路面上的细节', 'a')], 'RED HUB'),
        ('自拍用新滤镜或拉远', '哥谭涂鸦点的头像已经画好了。自拍时你想换个滤镜，还是把后面的墙也多拍一点？',
         [('换滤镜，想让画面跟当前的角色颜色搭起来', 'creative_edit_trial'), ('拉远，想把这个地方也放进照片里', 'game_recording')], 'PHOTO'),
    ]),
    ('过场之间接哪一段', '基于原生剧情和几个可见的固定任务节点。', [
        ('新人钟楼或第一关开场', '重玩第一关时，你会在岛上多看会儿新人和卢瑟，还是把时间留给钟楼的小丑和哈莉？',
         [('在岛上多看会儿，想重看自己做的角色头一回见卢瑟', 'a'), ('留给钟楼，想再看一遍那两个人怎么一唱一和', 'r')], 'INTRO PC'),
        ('博物馆或水中一关', '《Fight at the Museum》和《Sea-king Trouble》都开了。要重玩一关，你会点哪一项？',
         [('博物馆，想重新看上次忽略的陈列和小人动作', 'a'), ('海王那关，想把不熟的水下画面再认一遍', 'i')], 'PC ACH'),
        ('先继续天启星或看之前的地图', '天启星的故事关刚开。你想现在进去，还是先回地球枢纽把已接的支线做掉？',
         [('现在进去，想看故事为什么会换到这个地方', 'i'), ('回去收尾，想等旧地图那项完成了再走', 'f')], 'MAP ACH HUB'),
    ]),
    ('和同屏搭档怎么分一局', '使用 PC 本体同屏，不依赖线上。', [
        ('一个看角色提示或共同尝试', '两人卡在需要换人的机关边。你想请搭档看角色提示，还是一起把已经在场的人试一遍？',
         [('请搭档看提示，我去对照机关画面', 'r'), ('一起试几次，想看看换谁时会出现不同反应', 'creative_edit_trial')], 'SWITCH QUEST STEAM'),
        ('同屏进主线或逛哥谭', '朋友刚拿第二个手柄。你想先带他逛哥谭游乐区，还是一起开一关故事？',
         [('先逛游乐区，想让他随便看看会碰到什么', 'r'), ('先开一关，想一起把一个完整的目标做完', 'f')], 'MAP QUEST STEAM'),
        ('看卢瑟一段或补小套件', '同屏首关跑完了。下一把是按故事再看卢瑟和新人，还是走自由游玩补小套件？',
         [('按故事，想一起再看开头那几个人怎么碰上', 'a'), ('自由游玩，刚好两个人可以留意不同角落', 'r')], 'INTRO FREE COLLECT STEAM'),
    ]),
    ('游戏选择卡住的时候', '具体求助、回顾地图或先试手头的可用功能。', [
        ('开 Johnny DC 提示或先看场景', 'Johnny DC 出现了。这个积木机关看不明白时，你会现在听提示，还是自己先绕一圈？',
         [('听提示，想知道我漏看的究竟是哪一件', 'navigation_information_review'), ('先绕一圈，想凭提示图案自己找到起点', 'i')], 'PHOTO SWITCH'),
        ('看地图定位或顺路看看', '在大都会找不着路，只记得有个紫色标记。你会开地图，还是顺这条路再走一点？',
         [('开地图，想先把当前位置和目的地对上', 'navigation_information_review'), ('再走一点，想看看自己已经认出的地方会通到哪', 'i')], 'HUB SWITCH'),
        ('先拼散砖或找没有用过的人', '自由游玩看见可以拼起来的一堆积木。你是先拼起来看结果，还是从角色格换个本领试试？',
         [('先拼，想知道摆在眼前的零件本来要做什么', 'creative_edit_trial'), ('先换人，想看看他会不会在这块多出选项', 'i')], 'FREE QUEST COLLECT'),
    ]),
    ('自己做的人最记得哪一幕', '回想角色创建后在真实过场露面的样子。', [
        ('看到新脸或看新人进过场', '做好的 Rookie 第一次进故事了。你更记得刚选好脸的样子，还是过场里他站到卢瑟旁边的时候？',
         [('刚选好脸，记得当时一换就觉得像自己想要的人', 'creative_edit_trial'), ('站到卢瑟旁边，记得第一次觉得自创人物进了故事', 'a')], 'CREATE INTRO PC'),
        ('首次新能力或造型进地图', '回想 Rookie 第一次多了新能力和第一次穿自选衣服进哥谭，你更记得哪一件？',
         [('多了新能力，记得重新看见以前用不了的东西', 'i'), ('新衣服进哥谭，记得那身颜色放在街景里是什么样', 'a')], 'CREATE QUEST HUB'),
        ('最初的外观或后来重新改的一套', '旧档里换过几次 Rookie 的造型。现在先想起刚开档的第一套，还是后来因为剧情进展又改的那套？',
         [('第一套，每次想起新人还是那一身的样子', 'p'), ('后来的那套，记得换完后过场里的感觉变了', 'creative_edit_trial')], 'CREATE PC'),
    ]),
    ('哪座城市的哪段记忆', '用真正不同的地点和活动回想。', [
        ('哥谭游乐区或大都会单轨列车', '重想这个存档，你脑子里先出现的是哥谭的游乐区，还是大都会的单轨列车？',
         [('游乐区，记得玩到那儿时全是熟悉角色的画风', 'a'), ('单轨列车，印象深的是从另一边看整座城', 'i')], 'HUB MAP'),
        ('斯莫维尔或天启星的场景', '斯莫维尔和天启星都去过。再说哪边最想回去，你会选哪个？',
         [('斯莫维尔，喜欢留在小一点的地方多看看细节', 'a'), ('天启星，记得视野一换就像到了另一部故事', 'i')], 'HUB MAP ACH'),
        ('钟楼过场或哥谭自拍', '你更容易记住首关钟楼的一幕，还是在哥谭街边自己拍的那张照片？',
         [('钟楼，记得小人和场景一起动起来的样子', 'a'), ('照片，记得自己挑那块背景是为了拍什么', 'game_recording')], 'INTRO HUB PHOTO'),
    ]),
    ('反派故事里哪种关系最留得住', '从已玩主线和新版主角的关系回忆叙事。', [
        ('正义集团初见或反派熟悉后抱团', '讲这作开头，你会先讲代班的正义集团出现，还是先讲新人跟反派们混熟？',
         [('先讲代班的人，喜欢一开始就留了一个疑问', 'i'), ('先讲新人，记得这群反派是怎么渐渐凑到一起的', 'r')], 'TRAILER HUB PC'),
        ('初见小丑哈莉或先看卢瑟', '首关过场最想回看的，是新人初见卢瑟，还是后来小丑和哈莉同场？',
         [('卢瑟，想再看一眼自己的小人刚进故事是什么样', 'a'), ('小丑和哈莉，最记得两个人来回接话的节奏', 'r')], 'INTRO PC'),
        ('第一次到天启星或到大都会时', '剧情把大家带去天启星和早先到大都会，你更记得哪一次换场？',
         [('天启星，想起熟角色突然站进不一样的背景', 'a'), ('大都会，想起还没碰上后面那些人的时候', 'i')], 'HUB PC ACH'),
    ]),
    ('下一次还想留一项什么成果', '回想本体收藏、同屏和自由探索。', [
        ('小套件凑齐或真反派', '一关里拿到最后一件小套件和第一次把真反派积木条填满，哪件更想记住？',
         [('小套件，知道那关几件东西总算都归位了', 'game_recording'), ('积木条，记得那一把原来比想的顺很多', 't')], 'COLLECT'),
        ('同屏解开一件或自拍一张', '和朋友同屏时，有次拼好了想了很久的机关，也留过一张涂鸦自拍。哪件更容易聊起来？',
         [('拼机关，记得我们俩分别看见了哪块东西', 'r'), ('涂鸦自拍，拿出来一眼就认得当时站在哪', 'game_recording')], 'PHOTO QUEST STEAM'),
        ('自由游玩找旧道具或去看新角色', '通关后想再开游戏，你更想找一关漏掉的红砖，还是去大地图认识没见的角色？',
         [('找红砖，想知道那件惦记了几关的东西是什么效果', 'f'), ('见角色，想看看地图里还有谁能加入名单', 'i')], 'COLLECT QUEST HUB'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'LEGODCSVPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'LEGODCSV_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 2018 Steam PC 本体已经游玩、解锁的场景与功能回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='legodcsupervillainspc', title='乐高 DC 超级反派（LEGO DC Super-Villains）',
              game_ids=['steam-829110'],
              scope='2018 Windows Steam 本体：Rookie、哥谭及大都会等枢纽、原版剧情、同屏、自由游玩、自拍和收集。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 英文正式名 LEGO DC Super-Villains，简中门店文案采用 LEGO DC 超级反派。平台语言表列繁中。',
                               '只使用 2018 正式本体，含原版五件小套件每关、红砖与特殊自拍，不借付费剧情、远程功能或其他乐高作品。',
                               '只讨论游戏画面与积木、故事和预设界面。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='乐高 DC 超级反派 · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
