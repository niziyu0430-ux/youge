"""《合金天使：堕入伊甸》Windows 正式本体专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source('EDEN990380_CN', 'Reikon Games Steam 中文本体',
           'https://store.steampowered.com/app/990380/_/?l=schinese', 'official_store',
           '合金天使：堕入伊甸、正式 Windows 本体、轨道城莫比乌斯与 ASKA。'),
    source('EDEN990380_LIVE', 'Deep Silver 本体正式发售说明',
           'https://www.deepsilver.com/games/metal-eden/news/metal-eden-is-out-now-on-all-platforms', 'official_release',
           '2025 发行、数码记忆、角色身份、城市的表层与下层。'),
    source('EDEN990380_FAQ', 'PLAION 正式游戏问答',
           'https://hftr-support.plaion.com/en/games/metaleden/article/370-METAL-EDEN-Gameplay-FAQ/', 'official_product',
           '存档内重玩已完成任务、四档难度、NEXUS 恢复、三类模块分支、虚构轨道城。'),
    source('EDEN990380_RUN', 'Deep Silver 的 ASKA 地图移动说明',
           'https://www.deepsilver.com/games/metal-eden/news/gameplay-mechanics', 'developer',
           '墙面跑酷、喷气能量、跳板、滑索和钩索、机体树的慢动作。'),
    source('EDEN990380_ASKA', 'Reikon 与 Deep Silver 的 ASKA 人物和模块说明',
           'https://www.deepsilver.com/games/metal-eden/news/who-is-aska', 'developer',
           'NEXUS 重建、保存意识、机体模块、命核和三类升级方向。'),
    source('EDEN990380_VIDEO', 'Steam PC 正式本体全任务实玩',
           'https://www.youtube.com/watch?v=IT7ArgOhyas', 'gameplay',
           'Crash Course 教学、Paradise Lost 及后续各章，墙面和滑索，以及角色叙事。'),
    source('EDEN990380_ACH', 'Steam 本体成就和可收集记录',
           'https://steamcommunity.com/achievements/990380', 'official_product',
           'One Up、机体成长、难度及完成各任务后的记录。'),
    source('EDEN990380_COL', '正式版实玩收集检查',
           'https://www.powerpyx.com/metal-eden-trophy-guide-roadmap/', 'gameplay',
           '白色头盔是任务 One Up，检查点、任务回选和可选择存档位，与 PC 实玩共同核对。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('start', '利用初见教学与早期单人进度选择今天要做的事。', (
        ('Crash Course 刚教墙跑。你会多绕一段熟悉手感，还是直接接下一块平台？', '多跑一趟把感觉找准|熟悉规则后接着往前', 't q', 'EDEN990380_RUN EDEN990380_VIDEO'),
        ('第二次开《合金天使》，想从教学找回手感，还是挑战第一章高一档难度？', '回教学找回墙跑的感觉|第一章换高一档试试', 't k', 'EDEN990380_FAQ EDEN990380_VIDEO'),
        ('刚开始《Paradise Lost》，你想边听 NEXUS 边慢点走，还是先试试 ASKA 的移动？', '留心听 NEXUS 讲城市|先试试这片楼里的移动', 's f', 'EDEN990380_VIDEO EDEN990380_ASKA'),
    )),
    ('paths', '用莫比乌斯真实的跳板、墙面和钩点作选择。', (
        ('看到下一段的墙跑标记，你先停一下看看终点，还是直接起跑试路线？', '先认一下下一块落脚板|先跑一趟找手感', 'p t', 'EDEN990380_RUN EDEN990380_VIDEO'),
        ('第一次用跳板到高处。看见旁边还有平台，你绕去看看，还是往任务标记走？', '去未走过的平台看看|沿任务标记接下一段', 'w q', 'EDEN990380_RUN EDEN990380_FAQ'),
        ('钩索到了新层，眼前还有一条滑索。你接着坐过去，还是停一会儿看城市？', '接滑索，走到更远的那层|先看看这层下方的莫比乌斯', 'f a', 'EDEN990380_RUN EDEN990380_LIVE'),
    )),
    ('body', '在有限机体模块下决定升级风格。', (
        ('刚找到一个机体模块。你先补移动手感，还是投给命核能力？', '让 ASKA 移动顺些|先发展命核一侧', 'f b', 'EDEN990380_ASKA EDEN990380_FAQ'),
        ('刚解锁机体树的慢动作。下个模块继续给机体，还是换到命核那边？', '把机体这条线继续练下去|换到命核那边试试', 'g b', 'EDEN990380_RUN EDEN990380_ASKA'),
        ('拿到下一块模块时有三条升级路。你先看完整分支，还是把手上这一条接着练？', '先把三路说明翻完|接着投入已经习惯的一路', 'p g', 'EDEN990380_FAQ EDEN990380_ASKA'),
    )),
    ('collect', '在任务里的可见白头盔与既定进度间取舍。', (
        ('第一章旁路看到白头盔。你去捡 One Up，还是把眼前这段路先走完？', '绕一下去捡白头盔|继续眼前的任务路', 'c q', 'EDEN990380_COL EDEN990380_VIDEO'),
        ('眼前这段快到出口，角落可能还有拾取物。先到终点，还是多看一个平台？', '先把这一段做完|转去确认那块平台', 'q w', 'EDEN990380_FAQ EDEN990380_COL'),
        ('通关后发现有个任务没找齐白头盔。今天你回去补，还是另开一个难度？', '回任务补漏掉的头盔|从新难度重新走一遍', 'c k', 'EDEN990380_ACH EDEN990380_COL EDEN990380_FAQ'),
    )),
    ('nexus', '在同一件具体的科幻事务上选择自己在意的东西。', (
        ('第一次被 NEXUS 重建后回到任务。你先留意怎么回来的，还是继续刚才那段平台？', '想听清重建是怎么说的|先把那段平台重新走过去', 's t', 'EDEN990380_FAQ EDEN990380_ASKA EDEN990380_VIDEO'),
        ('NEXUS 再提起 ASKA 的过去。你想认真听完，还是让它作背景接着走？', '把这段关于她的话听完|边走边听，先玩眼前的一段', 'r f', 'EDEN990380_ASKA EDEN990380_LIVE EDEN990380_VIDEO'),
        ('知道市民的意识存成命核后，你先找关于伊甸计划的对话，还是多看这些舱体的布置？', '先理清计划为何开始|先看看装着命核的地方', 'p a', 'EDEN990380_CN EDEN990380_LIVE EDEN990380_VIDEO'),
    )),
    ('attempt', '对可重来的单人任务选择稳住当前体验或试别的办法。', (
        ('同一段跳台掉了两次。你沿原路线再跑，还是先换个角度看看？', '照熟的路线再试一趟|先看看别处有没有落脚点', 't p', 'EDEN990380_RUN EDEN990380_VIDEO'),
        ('离开莫比乌斯这一段前，快到检查点了。你走过去再停，还是今晚到这里就收？', '走到下个检查点再关|先休息，下回接着体验', 'q h', 'EDEN990380_FAQ EDEN990380_COL'),
        ('通关后想把墙跑练顺。你重玩《Paradise Lost》，还是新起更高档难度？', '挑熟悉的第一章慢慢练|开新难度一次走到底', 't k', 'EDEN990380_VIDEO EDEN990380_FAQ'),
    )),
    ('city', '在实际制作的轨道城空间里决定先看哪类细节。', (
        ('穿过莫比乌斯的第一片大空间。你先看看城的外轮廓，还是沿指示看下一层？', '找个位置看城市外轮廓|直接往任务下一层走', 'a w', 'EDEN990380_CN EDEN990380_VIDEO'),
        ('从高处滑向另一座楼，你想把注意力放在远处建筑，还是记住自己走过的那条线？', '看楼群和远处亮着的地方|留意滑索把两段路线怎么接上', 'a f', 'EDEN990380_RUN EDEN990380_VIDEO'),
        ('游戏越走越靠近城市下层。你愿意慢点看材料和光，还是先去听关于伊甸的下一段？', '慢一点看看这层的颜色和材质|先听故事怎么解释伊甸', 'a s', 'EDEN990380_LIVE EDEN990380_VIDEO'),
    )),
    ('route', '用不能原路返回的线性任务安排探索和过关。', (
        ('第一章的边路想去看看，但前面是下一段任务。你先绕一下，还是准备通关后再回？', '现在绕一眼可选平台|先走完，之后用任务回选', 'w q', 'EDEN990380_FAQ EDEN990380_VIDEO'),
        ('今晚只剩打一章的时间。你接下一段 ASKA 的故事，还是重过开场把路线摸透？', '先听后面的 ASKA 故事|回开头把平台路线看熟', 's t', 'EDEN990380_FAQ EDEN990380_VIDEO'),
        ('白头盔积到了你原先想要的数。你接着找剩的，还是停下回主路？', '再看一眼没找过的拾取处|够用了，直接去下一段', 'c h', 'EDEN990380_COL EDEN990380_ACH'),
    )),
    ('motion', '回想实际走过的虚构空中路径。', (
        ('第一次顺着墙跑过空处，记得更清的是动作接上了，还是莫比乌斯一下铺开？', '从一小面墙连到另一边|越过空处时城市铺开', 'f a', 'EDEN990380_RUN EDEN990380_VIDEO'),
        ('回想《Paradise Lost》，先冒出来的是跳板起落的节奏，还是支路里意外找到东西？', '跳板把几段移动连起来|偏一点路线就撞见拾取物', 'f w', 'EDEN990380_RUN EDEN990380_VIDEO EDEN990380_COL'),
        ('长滑索那段最留下的是声音和高处景色，还是顺利到另一端那一下？', '景色和远处的声音|到了另一边才松一口气', 'a f', 'EDEN990380_RUN EDEN990380_VIDEO'),
    )),
    ('upgrade', '回顾机体升级和回到任务的反馈。', (
        ('第一块机体模块花掉时，你喜欢的是有一条新路能试，还是想把常用那条一直点下去？', '有几路可以自己挑|能把熟悉这条一路养起来', 'b g', 'EDEN990380_ASKA EDEN990380_FAQ'),
        ('试过慢动作后，最有意思的是画面变慢，还是终于看懂一段平台怎么接？', '看到整个画面一下放慢|终于看清那段移动的顺序', 'a t', 'EDEN990380_RUN EDEN990380_ASKA'),
        ('收过白头盔后，印象深的是它避开了一次重来，还是看到收藏又多了一项？', '有它就能把眼前这段接住|想把找到的白头盔数上来', 'f c', 'EDEN990380_COL EDEN990380_ACH'),
    )),
    ('memory', '回想真实人物、科幻道具与作品画面。', (
        ('提到 ASKA，你记得的是她能回到 NEXUS 重建，还是她去找市民的原因？', '记得意识回来再造机体|记得她为什么要把人找回来', 'i s', 'EDEN990380_FAQ EDEN990380_ASKA'),
        ('见过伊甸计划的后段，你先想起莫比乌斯的样子，还是 ASKA 对自己过去的疑问？', '记得那座巨大的轨道城|记得她一路追问自己的过去', 'a r', 'EDEN990380_LIVE EDEN990380_VIDEO'),
        ('NEXUS 的声音和莫比乌斯的灯色，你哪一边更能想起自己刚来时的感受？', '听到 NEXUS 就想起剧情开场|看到那种光就想起这座城', 's a', 'EDEN990380_VIDEO EDEN990380_LIVE'),
    )),
    ('return', '把复玩原因放在能具体重见的任务上。', (
        ('再打开游戏，你更想找第一章没看完的地方，还是重听开头 ASKA 的故事？', '补一下莫比乌斯的边路|把开头那几段对话听完整', 'w s', 'EDEN990380_FAQ EDEN990380_VIDEO'),
        ('给朋友推荐其中一段，你会带他看看连续墙跑，还是先说城市为何变成这样？', '给他看 ASKA 怎么在墙面间跑|先讲一座轨道城的来历', 'f s', 'EDEN990380_RUN EDEN990380_LIVE'),
        ('关卡回选里你先挑一段画面很熟的，还是那关还有 One Up 没找到的？', '挑最想再看的那块地方|挑白头盔还没有补过的任务', 'a c', 'EDEN990380_FAQ EDEN990380_COL'),
    )),
]


PACKS = [pack(
    'metaledenoriginal', '合金天使：堕入伊甸', ['steam-990380'],
    'Reikon Games 2025 Windows 原版单人本体，地图移动、机体、任务与科幻剧情。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('按正式本体可实装的关卡、角色和设置核证。', '首周目早期经历可以支持每题位，未用测试版或不稳定的新增模式。'))]
PACKS[0]['sources'] = SOURCES
