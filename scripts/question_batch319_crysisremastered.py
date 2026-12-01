"""Crysis Remastered, Steam Windows edition of the first game."""

from question_authoring import pack, source, three_situations

SOURCES = [
    source('CRR_PC', 'Crytek Steam Windows 本体', 'https://store.steampowered.com/app/1715130/?l=schinese',
           'official_product', '单人版本、灵山群岛、开放区域、纳米服和 Steam 成就'),
    source('CRR_ISLAND', 'Crytek 重制版官网', 'https://www.crysis.com/crysis-remastered/',
           'developer', '诺曼、群岛救援故事、重制版场景与不同地域'),
    source('CRR_PIXELS', 'Crytek 重制版画面对比发布资料',
           'https://press.crytek.com/crysis-remastered-comparison-trailer-released-today',
           'developer', '画质设置 Can It Run Crysis?、光追、水面、植被和纳米服贴图'),
    source('CRR_PATCH', 'Crytek Windows 补丁公告',
           'https://www.crytek.com/news/crysis-remastered-patches-for-pc-and-nintendo-switch',
           'developer_patch_notes', 'Windows 的经典纳米服模式、原版控制与回归章节 Ascension'),
    source('CRR_DLSS', 'Crytek Windows DLSS 更新公告',
           'https://www.crytek.com/news/crysis-remastered-adds-dlss-support-for-pc',
           'developer_patch_notes', '支持相应显卡时可以开启 DLSS、保留经典菜单和控制选项'),
    source('CRR_PLAY', 'Windows 重制版完整实机及章节时间轴', 'https://www.youtube.com/watch?v=BG8-Ks21tTQ',
           'firsthand_gameplay_video', '海岸、村落、考古遗址、失重外星空间、冻林、Ascension 和最后航母段'),
    source('CRR_STORY', 'Windows 初代重制版全章过场与游玩实录', 'https://www.youtube.com/watch?v=WHARvSbg6m0',
           'firsthand_gameplay_video', '诺曼、先知、赛可与海伦娜的出场顺序，冻林、航母和片尾折返'),
    source('CRR_ACH', 'Steam Windows 重制版成就', 'https://steamcommunity.com/achievements/1715130',
           'official_achievement', '各档难度、Keen Observer、This Is My Rifle、Cool In A Crysis、Crysis Averted 等成就'),
    source('CRR_REPLAY', 'Steam 玩家整理的重制版章节成就',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=2775933218',
           'firsthand_gameplay', '按任务载入已经完成的关卡，记录支线和完成章的实际触发位置'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'

SCENES = [
    ('第一次停在海边', '比较试玩重制画面和继续摸索岛上路线。', (
        ('Contact 天刚亮，诺曼还在海边。你会在水边停一会儿看天色，还是沿着岸边继续走？',
         '多待一下，想看重制版里水面怎么亮起来|沿岸走，想看看过了这一弯会到哪', 'a w', 'CRR_PLAY CRR_PIXELS'),
        ('Recovery 走到村口，村里的房子和外面的坡林都看得见。你想把哪边先逛一遍？',
         '进村看看屋子和街道怎么挨在一起|往坡林走，想先认认整个山谷', 'y w', 'CRR_PLAY CRR_PC'),
        ('Relic 找到考古区时，你会多看一眼遗址的样子，还是先跟着那条调查线往下走？',
         '先看看遗址，想知道这里到底挖出了什么|先跟调查，想知道诺曼在找的人去了哪', 'w s', 'CRR_PLAY CRR_STORY'),
    )),
    ('把纳米服和手感调顺', '比较保留旧操作、试新操作或练习输入。', (
        ('重制版能切回经典纳米服圆盘。第一次打开设置，你更愿意先选哪种？',
         '选经典圆盘，每次切换都看得见自己选了哪档|先玩默认，试试不用停下来打开圆盘的手感', 'r i', 'CRR_PATCH CRR_DLSS'),
        ('第一次站在海岸的石头旁。你想先试纳米服的强化跳，还是沿着岸走一段看看自己会跑到哪？',
         '先跳几次，看同一块石头穿着纳米服能跳多高|沿岸走走，先认出一段我自己喜欢走的路', 't w', 'CRR_PC CRR_PLAY'),
        ('用重制版操作玩了一章，切纳米服时还是会按成原来的样子。你会调回经典，还是留着默认再练一会儿？',
         '调回经典，旧手感就是我想重温的那部分|留着默认，到好走的路面把几个动作练连贯', 'r t', 'CRR_PATCH CRR_DLSS'),
    )),
    ('到画面菜单里改一项', '比较画面取舍、实测反馈和连贯游玩。', (
        ('打算重走 Contact 的海岸，你想试一次最高画质，还是沿用平时顺手的那档？',
         '试最高那档，想看看老画面重制后能到什么样|保留常用档，想一口气从天黑接着玩到天亮', 'a h', 'CRR_PIXELS CRR_PLAY'),
        ('电脑支持 DLSS，冻林里一转身就觉得不太顺。你先开 DLSS 再试一遍，还是先把这一章玩完？',
         '先开再比一趟，转两次视角就知道差在哪|先玩完，刚走出外星洞里，不想在这里中断', 'f s', 'CRR_DLSS CRR_PLAY'),
        ('河边的反光和远处的树林你都想看。只有一点时间调画面，你先比较水面光影，还是先确定转视角顺不顺？',
         '来回看水边，想先弄清重制的光感自己喜不喜欢|先转一圈，玩起来顺了再慢慢看其他地方', 'a f', 'CRR_PIXELS CRR_DLSS CRR_PLAY'),
    )),
    ('走进完全不一样的场景', '比较主动摸索空间、理清行进或追着剧情走。', (
        ('进 Core 后脚下没了地面。你会先在宽一点的地方转几次身，还是先看那个有亮光的方向通到哪？',
         '转几次，先适应上下都能走的感觉|去看看亮处，想知道失重洞穴的下一段长什么样', 't w', 'CRR_PLAY'),
        ('Awakening 从考古营地进到山体内部。你会停一会儿把走过的空间连起来，还是继续往里看发生什么？',
         '停一下，想把外面遗址和刚才进去的地方对上|继续走，就想知道里面等着诺曼的是谁', 'p s', 'CRR_STORY CRR_PLAY'),
        ('Paradise Lost 从洞里出来，眼前突然变成冻住的丛林。你先看还有哪些地形能认出来，还是赶着去听先知的消息？',
         '看看附近，想找出哪些地方还像原来的岛|跟着先知，想知道他从岛上回来以后有什么变化', 'p s', 'CRR_ISLAND CRR_PLAY CRR_STORY'),
    )),
    ('熟悉的关卡怎么重玩', '比较重温个人片段、选不同章节或完成成就。', (
        ('打通后只想挑一关。你会重开回归的 Ascension，还是回到同样印象很深的失重洞穴？',
         '玩 Ascension，想再看看岛上那团东西从空中是什么样|回 Core，想再体会头一次分不清上下的感觉', 'w h', 'CRR_PATCH CRR_REPLAY CRR_PLAY'),
        ('重开 Contact 时还有没做过的支线。你先找支线提示，还是直接回你最喜欢的那段海岸？',
         '找支线，把上次没看过的那部分玩出来|回海岸，就想再走一次熟悉的开场', 'q h', 'CRR_ACH CRR_REPLAY CRR_PLAY'),
        ('这次回到 Onslaught，你想完成用开场那辆车走完整章的成就，还是挑一段开阔地重温？',
         '试那个成就，有一条说得清的条件更想完成|挑开阔地，最想找回当时一眼看到大片地形的感觉', 'q w', 'CRR_ACH CRR_REPLAY CRR_PLAY'),
    )),
    ('选一个能继续投入的目标', '比较补收集、学习和故事推进。', (
        ('简单难度通关了，成就页还缺三段 Delta。你先选熟关试一次，还是回去补第一次没看完的支线？',
         '试熟关，想拿同一段来看看自己进步多少|补支线，才知道这趟救援还有哪些被我漏了', 't c', 'CRR_ACH CRR_REPLAY'),
        ('已经收下通关成就，Keen Observer 还没亮。偶尔再开一次，你会追这项支线成就，还是单纯从你最熟的一章玩？',
         '补支线成就，想在档案里把它点亮|玩最熟的一章，熟悉的纳米服场景就够我玩一阵', 'c h', 'CRR_ACH CRR_REPLAY'),
        ('重玩开始前，你想把整个前段再顺着走一遍，还是单独跳到船上的 Reckoning？',
         '从前段走，想从小队落岛开始把故事顺回来|跳到船上，那一章够集中，很快就能回到最想看的地方', 's q', 'CRR_PLAY CRR_REPLAY'),
    )),
    ('剧情往哪里接', '比较在同一场景里关注人物、现场和下一步。', (
        ('诺曼在山里看到海伦娜后，遗址的事和她讲的事都绕不过去。你更想弄明白哪边？',
         '她怎么参与到岛上的科研里，进来以前发生了什么|遗址到底是座什么样的地方，外星东西从哪冒出来', 'r p', 'CRR_STORY'),
        ('Exodus 碰到别的人也在试图离岛。你会先顺着这段听他们在说什么，还是更想看看离开冻林以后岛是什么样？',
         '先听人说话，想弄清岛上还有谁能一起离开|先认认外面的岛，冻林和前面走过的地方差太多了', 'o w', 'CRR_PLAY CRR_STORY'),
        ('在航母段有一阵能看到内部和甲板。你更想跟着海伦娜看她讲出的情况，还是多看几眼船上的环境？',
         '跟海伦娜，想知道她是怎么一块块拼出真相的|看船上，喜欢这段从狭窄舱室走到敞开甲板的感觉', 's a', 'CRR_PLAY CRR_STORY'),
    )),
    ('开下一小段前怎么留时间', '比较按一章收尾、留在想看的过渡或折回验证。', (
        ('走完 Awakening，接下来的 Core 跟岛外完全不同。只剩一点时间，你会到这里收，还是先进去熟悉一下？',
         '先收，下次想拿一整段时间玩这个洞|先进去看看，光是换成失重走法就已经想试', 'y i', 'CRR_PLAY CRR_STORY'),
        ('玩过飞离岛的 Ascension，前面没细看冻住的山林。有一点空闲，你会回去走走，还是把最后一章接上？',
         '回冻林，从空中看到岛以后想看看地面哪里变了|接最后一章，想趁还记得这一路把撤离后的事看完', 'w s', 'CRR_PATCH CRR_PLAY CRR_REPLAY'),
        ('同一段关卡已经重玩了两遍。接下来你还想用经典菜单再跑一次，还是去没怎么留意过的章节？',
         '再跑一次，换操作方式后想用熟路看看手感|换一章，想让这次回来至少遇到一件没细看过的事', 'f w', 'CRR_PATCH CRR_REPLAY'),
    )),
    ('最先想起的风景', '回顾美术、世界变化和氛围。', (
        ('说到重制版最舍不得赶路的地方，你脑子里先出现海上的清晨，还是冻林刚亮起来那会儿？',
         '海面变亮，我喜欢开头能慢慢看过去|冻林那段，熟悉的树和地面突然换了一种样子', 'h a', 'CRR_PLAY CRR_PIXELS'),
        ('如果只能用一处场景讲这座岛怎么变了，你会选醒来的遗址，还是穿到里面才懂的失重洞穴？',
         '遗址，人在里面做过什么比洞到底多大更有意思|洞穴，上下都变了才觉得这真不是寻常的岛', 's w', 'CRR_PLAY CRR_STORY'),
        ('回想最后几章，你更想留下 Ascension 看见的岛，还是回到航母时那阵突然进了人群的感觉？',
         '从空中看岛的画面，想把之前待过的地方连起来|航母上碰到的人，太久没见到这么多人说话了', 'p o', 'CRR_PATCH CRR_STORY'),
    )),
    ('哪处人物最让你记住', '回顾对个人、关系和情节的注意力。', (
        ('听见先知重新出现，哪一点让你更想接着玩？',
         '想看他变成这样以后，和诺曼还能不能像之前那样说话|想弄清他在岛里经历的事，能和洞里的变化对上多少', 'o p', 'CRR_STORY'),
        ('说到赛可和海伦娜，你先想起赛可回来接人的一幕，还是海伦娜在航母上说明情况的那阵？',
         '赛可回来的那一幕，我记得最清楚的是几个人终于见面|海伦娜讲的那阵，很多前面看不明白的事才接起来', 'o p', 'CRR_STORY'),
        ('片尾已经有机会继续离岛，最后又听到了先知。你记住的是转身回去的决定，还是这座岛留下没说完的事？',
         '决定回去那一下，我想的是队里还有谁没回来|没说完的事，我想知道那个球里还有什么', 'r s', 'CRR_STORY'),
    )),
    ('什么让重制值得回去', '回顾重制设置、游玩手感与个人目标。', (
        ('要说重制版里最愿意花时间的一项，你会讲水面和树林的变化，还是经典纳米服菜单终于回来了？',
         '水和林子，玩过的路线也能停下来重新看看|经典菜单，我记得当年切档是怎样的一套动作', 'a r', 'CRR_PIXELS CRR_PATCH'),
        ('有人问你会把哪部分重制给老玩家看看。你会给他看最高画质下的开场，还是直接打开回归的 Ascension？',
         '开场，海岸的变化最容易一眼看见|Ascension，那是我更想重新经历的一整段', 'a s', 'CRR_PIXELS CRR_PATCH CRR_PLAY'),
        ('重玩完后，你对哪种变化最有感触？',
         '把 DLSS 之类的设置调到顺手，从头到尾都玩得更连贯|可以在经典和默认纳米服手感间挑合自己口味的一种', 'f i', 'CRR_DLSS CRR_PATCH'),
    )),
    ('哪些片段留到下次', '回顾偏好的游玩理由和终章感受。', (
        ('下一次隔很久再回来，你想从海滩重新认这座岛，还是把忘得最厉害的 Core 再玩一遍？',
         '回海滩，每次打开还想有刚落到一座新岛的感觉|去 Core，想看看以前迷方向的地方这次能不能理清', 'w t', 'CRR_PLAY CRR_REPLAY'),
        ('回想整个重制战役，你更想留一张海岸的画面，还是留着一项终于亮起来的章节成就？',
         '海岸的画面，想起来还是那个色调和水的样子|章节成就，看到它就知道哪一段当时花了我时间', 'a g', 'CRR_PIXELS CRR_PLAY CRR_ACH'),
        ('讲起片尾，你最想和同样玩过的人聊返岛的那句话，还是聊冻林、空中和船上哪一段自己最想重来？',
         '聊返岛，就那一会儿最想知道别人怎么想那几个人|聊要重来的一段，每个人留下的记忆可能都在不同地方', 's o', 'CRR_STORY CRR_PLAY'),
    )),
]

PACK = pack('crysisremasterpc', '孤岛危机：重制版', ['steam-1715130'],
            'Crytek 初代 Steam Windows 重制版。按重制版实际开启的设置、章节、场景与剧情作答。',
            [three_situations(number, title, purpose, *scenarios)
             for number, (title, purpose, scenarios) in enumerate(SCENES, 1)],
            notes=('区分了 Crytek 2007 年原版、重制三部曲合集和两部续作。'
                   '画质只在设备实际支持时比较，Ascension 按补丁补回后的 PC 版本。',))
PACKS = [PACK]
