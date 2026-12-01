"""Call of Duty: Modern Warfare 4 (2026), Windows game and base modes."""

from question_authoring import pack, source, three_situations

BLOG = 'https://www.callofduty.com/blog/2026/10/call-of-duty-modern-warfare-4-'
SOURCES = [
    source('MW426_PC', 'Activision 简中 Windows 正式商品', 'https://store.steampowered.com/app/4435490/?l=schinese',
           'official_product', '2026 独立正式商品、PC、官方中英名称、战役、多人和字幕显示'),
    source('MW426_LAUNCH', 'Activision 2026 年正式发行公告', BLOG + 'live-worldwide-now',
           'official_product', '本体已公开发行、战役、多人和 Hajin DMZ 独立玩法入口'),
    source('MW426_CAMP', 'Activision 16 章及通关奖励', BLOG + 'campaign-early-access-live-now',
           'developer', 'Park、Price、地区、战役名片、头像徽章、加载画面与玩家角色奖励'),
    source('MW426_STORY', '本体 Windows 16 章与片尾实录', 'https://www.youtube.com/watch?v=EMH3QfUt3KY',
           'firsthand_gameplay_video', 'Windows 战役停车场外景、城市章、双路线、片尾与剧情原画'),
    source('MW426_MISS', '本体 16 章关卡和过场索引',
           'https://www.keengamer.com/articles/guides/call-of-duty-modern-warfare-4-campaign-walkthrough-all-16-missions-in-order/',
           'firsthand_gameplay', 'Mayhem、Out in the Cold、Hired Gun、Traffic、Gone Dark、Greater Good 的顺序与人物'),
    source('MW426_MOVIE', '据本体 Cinematics 菜单核对的条目', 'https://codexhq.gg/modern-warfare-4/campaign/',
           'firsthand_gameplay', '回看对应的过场、地点、对话和切换视角'),
    source('MW426_MULTI', 'Activision 2026 本体多人地图目录', BLOG + 'ready-for-launch-maps-modes',
           'developer', 'Library 等多人地图、新地图和旧区画面介绍'),
    source('MW426_PROF', 'Activision 多人生涯与自定档案', BLOG + 'ready-for-launch-progression-prestige',
           'developer', '常规／经典威望、档案、名片、徽章、展示墙、外观与颜色'),
    source('MW426_PLAYERS', 'Activision 正式本体人物选择', BLOG + 'launch-multiplayer-operators-weapons-equipment-create-a-class',
           'developer', '角色可用于自定义栏、已解锁外观、开始活动时的玩家人物选择'),
    source('MW426_DMZ', 'Activision DMZ 基地和仓库功能', BLOG + 'dmz-how-to-play-forward-operating-base-guide',
           'developer', '任务簿分页、仓库排序、角色背包、生涯面板、基地成长；限画面与收集'),
    source('MW426_RESULT', 'Activision DMZ 回局结算栏目', BLOG + 'dmz-deep-dive-hajin',
           'developer', 'Hajin 城区场景、基地、结算清单和评级、等级与完成任务摘要'),
    source('MW426_SEASON', 'Activision 首季本体实装修订',
           'https://www.callofduty.com/patchnotes/2026/11/call-of-duty-modern-warfare-4-season-1-patch-notes',
           'developer_patch_notes', '季更已确认的多人和 DMZ 菜单、据点任务与名片跟踪'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'

SCENES = [
    ('打开游戏后先从哪进', '比较主线、整理个人资料或安排下一件事。', (
        ('《现代战争4》里 Mayhem 和纽约的 Out in the Cold 都已打开。只想回看一个开头，你先点哪个？',
         'Mayhem，想先看初到 Hajin 时 Park 怎么遇到那些人|纽约那章，想再看看普莱斯一出场交代了什么', 'r s', 'MW426_CAMP MW426_MOVIE MW426_STORY'),
        ('多人模式回到生涯页。你先进进度看新解锁，还是点个人档案试另一张名片？',
         '看新解锁，想知道下一个目标离现在多远|试张名片，想让自己的资料页换个新样子', 'g a', 'MW426_PROF'),
        ('DMZ 回到基地以后，指令页出了新目标，仓库还有这回带回来的东西。你先打开哪个？',
         '先读指令，想知道这个区域还会讲什么|先开仓库，想把这回带回来的东西理清楚', 's y', 'MW426_DMZ'),
    )),
    ('一段进度刚开出一种东西', '比较推进路线、挑选外观和保留收藏。', (
        ('战役已经拿到 No More Rules 名片，下一段还没玩完。你先给资料页换名片，还是接着打故事？',
         '先换，想把这段刚看到的事留在头像旁边|接着打，剧情换了地方，想先看下一章', 'a s', 'MW426_CAMP MW426_PROF'),
        ('多人资料有一枚新徽章，也有一张一直用的名片。你试着把新的和原来的搭在一起，还是换一套同主题资料？',
         '把新旧放一起，想找一个自己看着顺的搭配|换成同主题，喜欢在资料页一眼认出这一组', 'i a', 'MW426_PROF'),
        ('DMZ 指令做完后，结算页既给了奖励，也有一页列出带走的东西。你先点哪一页？',
         '先看奖励，想知道哪项是这条指令单独给的|先看东西，想看看地图里绕那一下有什么收获', 'q c', 'MW426_RESULT MW426_DMZ'),
    )),
    ('两个人出现在同一条故事里', '看人物、其个人进度和不同故事入口。', (
        ('两条战役线已经都出现了。章节选单里，你先回 Park 的早期章节，还是找普莱斯和瓦拉瑞亚在巴黎碰面的那段？',
         '回 Park 那边，想再看他怎么认识一路同行的人|去巴黎，想看这两个人怎么会决定一起行动', 'r s', 'MW426_STORY MW426_MOVIE MW426_CAMP'),
        ('多人已解锁 Cho 和 Park。你给常用的自定义栏配上刚开的人，还是留着熟悉的那位？',
         '换新开的，想看看角色进界面时有什么不一样|留熟的，自己常用的那一栏已经和这个人连在一起了', 'i r', 'MW426_CAMP MW426_PLAYERS'),
        ('DMZ 活跃名单有常用角色，也有另一个背包和进度独立的人。回到基地选谁先看？',
         '选常用的，想看看这一趟又为他留下什么|先看另一个，想趁这趟给新角色也留下一点进度', 'r g', 'MW426_DMZ'),
    )),
    ('地图想看哪处风格', '比较场景、人物和熟悉地点。', (
        ('Traffic 的巴黎段和 Gone Dark 的孟买段都看过了。你先从过场里回看哪一个？',
         '巴黎段，想再看那里的城市画面怎么接回人物|孟买段，灯光和桥段的味道更容易想起来', 's a', 'MW426_MOVIE MW426_MISS MW426_STORY'),
        ('多人玩过 Library，也玩过更新回归的 Shoot House。现在只想从地图表里挑一张旧熟图，你选哪个？',
         'Library，想再看看室内布置和光线|Shoot House，那张熟图的新画面一眼能和以前对上', 'a s', 'MW426_MULTI MW426_SEASON'),
        ('DMZ 指令里既有熟悉的 Hajin 城区，也有没留意过的郊外。你先翻哪个地点的目标？',
         '先翻城区，想看看常经过的地方还有什么能做|先翻郊外，想看看地图上没走过的那一片会讲什么', 'q w', 'MW426_RESULT MW426_DMZ'),
    )),
    ('进度要按哪种节奏走', '看个人记录、提升路径和自定规则。', (
        ('战役打到中段，你有空继续下一章，也能回已开的过场对一下纽约和巴黎的顺序。你先做哪边？',
         '先对顺序，想弄清这两地在同一段故事里怎么接|先下一章，故事开到这里比较想顺着看完', 'p q', 'MW426_MISS MW426_MOVIE'),
        ('达到可选威望的等级后，经典路线会重置部分解锁，常规会保留。你更愿从哪条接着玩？',
         '经典，想再走一回逐项开出来的过程|常规，想把已有的东西继续用在下一段进度', 't g', 'MW426_PROF'),
        ('DMZ 仓库有很多重复的普通物品，也有不常见的几件。你先按种类归并，还是切到稀有度找出那几件？',
         '按种类归并，下几回进菜单一眼能找到|按稀有度看，想先挑出这几趟最少碰到的东西', 'y c', 'MW426_DMZ'),
    )),
    ('现在看哪一页比较有用', '看资料、收藏、结算后的复盘。', (
        ('刚看过 Hired Gun，章节里还有错过的几句对白。现在打开过场字幕再看，还是直接去下一章？',
         '开字幕，想把几个人刚见面说的事弄清|下一章，想先看到他们把事情带到哪', 'p s', 'MW426_PC MW426_MOVIE MW426_MISS'),
        ('多人生涯的资料页里，名片挑战快完成，徽章也换得了。你是先确认还差什么，还是把喜欢的徽章挂上？',
         '先看挑战，想知道进度还差多少|先换徽章，一打开资料最想看到的就是这一枚', 'g a', 'MW426_PROF MW426_SEASON'),
        ('DMZ 离开一局后能看总评级，也能单独看任务完成摘要。你刚回基地时先读哪项？',
         '总评级，想和前一局的结果放在一起看|任务摘要，想知道这一次有哪些事终于勾掉了', 'k q', 'MW426_RESULT'),
    )),
    ('过一会再开下一局', '看留时间给已有角色、同伴或空间偏好。', (
        ('你已玩到 Greater Good。现在想继续收尾，还是先回 Mayhem 看开头的场景和现在对不对得上？',
         '先把结尾看完，跟了这么久想看到几个人的去向|回 Mayhem，想趁还记得后来那些事看看开头', 's p', 'MW426_CAMP MW426_MISS MW426_MOVIE'),
        ('多人生涯的展示区可以放角色或画面。你先改一个最常进场的人，还是换掉背后的壁纸？',
         '先改角色，想让朋友在资料里先看见这位|先改壁纸，整个页面的颜色我想换一换', 'r a', 'MW426_PROF MW426_PLAYERS'),
        ('DMZ 基地已能把物品放进共享仓。你先整理多个角色都用的东西，还是等同伴上线再一起核这趟的收获？',
         '先整理，想知道自己库里到底还留了什么|等同伴，一起把当时各自找到的东西对一遍', 'y o', 'MW426_DMZ MW426_RESULT MW426_LAUNCH'),
    )),
    ('这周想把哪项做完', '看完成一个自选目标、尝试其他菜单或比较系统。', (
        ('战役还剩几章。你是顺着剧情往下打，还是先翻已开的 Ready Line 加载画面和其他通关纪念？',
         '直接往下看，想知道现在这条线最后落到谁身上|先看纪念，几样刚开的东西想认一下各自出自哪章', 's c', 'MW426_CAMP MW426_PROF'),
        ('多人威望奖励里有几代主题加载画面。你想找自己最早玩过的那代，还是先看接下来就能开哪张？',
         '找最早那代，一看画面就能想起当年怎么玩|先看快开的那张，想知道这条进度下一格给什么', 's g', 'MW426_PROF'),
        ('DMZ 指令簿有一项当前在做，也有前一页漏看的叙事信息。在出去前你先翻哪处？',
         '当前项，想看看做到什么算完成|前一页，先弄清这个目标为什么会在这出现', 'q s', 'MW426_DMZ MW426_RESULT'),
    )),
    ('地点改变时记得什么', '回看不同章节、竞技地图和地图记忆。', (
        ('从 Hajin 切到纽约时，后来第一次想起这代战役，你先记得 Park 线的开场，还是普莱斯去了什么地方？',
         'Park 那边，开场那几个人同时出现很难忘|普莱斯那边，忽然从半岛到了另一个城市很鲜明', 'r w', 'MW426_CAMP MW426_STORY MW426_MISS'),
        ('回想玩过的 Library，最先浮现的是那一块室内场景，还是你第一次在这张图跟朋友一起打完时的感觉？',
         '场景，进去看布局时我就记住了|和朋友一起那次，过了一阵也会想起是谁一起玩', 'a o', 'MW426_MULTI MW426_LAUNCH'),
        ('玩 DMZ 在 Hajin 走过不同方向后，你先想起城市轮廓，还是某次回基地才在任务簿看到的那一段故事？',
         '城市轮廓，打开地图时就在想还会去哪|任务簿那段，回去才知道上回做的事和谁有关系', 'w s', 'MW426_RESULT MW426_DMZ'),
    )),
    ('拿到的东西后来还会看吗', '回看纪念、角色和陈列。', (
        ('通关后再看战役奖励，你最想留的是 Gone Dark 徽章，还是那几位后来能选到的故事人物？',
         '留徽章，从图案能想起来当时那一章|留人物，看到他们出现在别的界面还会想起剧情', 'c r', 'MW426_CAMP MW426_PROF'),
        ('看自己早期的多人展示时，你更愿留常挂的旧名片，还是把新做完的威望图标搬到现在的档案？',
         '留旧名片，那段时间别人一眼就能认出是我|放新图标，想记下最近这一段确实已经走完', 's g', 'MW426_PROF'),
        ('DMZ 仓库里还留着几件稀有物。你现在回想更记得第一件拿到手，还是基地真正多出地方能藏下来？',
         '第一件，眼前出现那件东西时记得最深|基地空出地方后，喜欢慢慢把常用和收藏分开', 'c y', 'MW426_DMZ MW426_RESULT'),
    )),
    ('起初和后来哪一刻印象深', '回看角色故事、完整经历与统计。', (
        ('Greater Good 看完，你更先想到 Park 这一整条线的变化，还是巴黎和孟买先后出现时的城市画面？',
         '想 Park，开头和最后放在一起能看出他的变化|想两座城，游戏里各有几幕很容易认出来', 'r a', 'MW426_STORY MW426_MISS MW426_MOVIE'),
        ('用过两种威望后，你先想起选下去的那刻，还是终于解锁出熟悉系列图标时的感觉？',
         '选的那刻，先前的东西到底保不保留我想了挺久|解锁图标，那张图一下想起以前玩过的几部', 'b s', 'MW426_PROF'),
        ('DMZ 有一局评级很好看，另一局却终于做完一条指令。隔一阵想回顾时，你先记得哪个？',
         '评级好的那局，后来拿其它几局来比过|做完指令那局，好几次没解决的事那天收尾了', 'k q', 'MW426_RESULT MW426_DMZ'),
    )),
    ('改天重新打开想看哪一种', '回看偏爱的故事、社交经历和继续尝试。', (
        ('如果只能重看一小段，你会选最初亮起游戏标题的片头，还是看完主线才放出来的片尾？',
         '片头，想重温第一次觉得这套故事开始了的那一刻|片尾，想把结尾之后突然多出来的那点事看清', 'a s', 'MW426_MISS MW426_STORY MW426_MOVIE'),
        ('回到多人以后，你更愿意找朋友选一张两人都熟的图，还是接着做一个没完成的名片挑战？',
         '找朋友，同图放给两个人总会聊起不同的事|补挑战，看到那份点开还空一点就想收尾', 'o c', 'MW426_MULTI MW426_PROF'),
        ('再次打开 DMZ 基地，你最想去看的是自己曾用过几回的角色资料，还是指令页里还没读完的故事？',
         '角色资料，他背包和这一段进度都认得出来|指令页，之前跟着做了事但后面还有内容想看', 'r s', 'MW426_DMZ MW426_RESULT'),
    )),
]

PACKS = [pack(
    'modernwarfare4pc316', '使命召唤：现代战争 4（2026）', ['steam-4435490'],
    '2026 Activision Windows Steam 正式独立正篇，含本体战役、已开放多人配置及 Hajin DMZ。',
    [three_situations(number, name, purpose, *scenarios)
     for number, (name, purpose, scenarios) in enumerate(SCENES, 1)],
    notes=('每个题位各有战役、多人、DMZ 的独立情境，没体验确认后可继续换对应一项。',
           '题面采用已发布的故事、场景、收藏页、普通菜单和统计。Warzone 为独立条目。'),
)]
