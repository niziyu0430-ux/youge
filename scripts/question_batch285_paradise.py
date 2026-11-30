"""Paradise Killer, Kaizen Game Works Windows release."""

from question_authoring import pack, source, three_situations

SOURCES = [
    source('PK_PC', '发行方 Steam 简中商店', 'https://store.steampowered.com/app/1160220/?l=schinese',
           'official_product', '天堂杀手、Windows PC、爱逝女士、自由调查和法庭'),
    source('PK_DEV', 'Kaizen Game Works 开发者说明', 'https://kaizengameworks.com/portfolio-items/paradise-killer/',
           'official_product', '自由选择调查顺序、Starlight 记证据、论点与结案、可以何时开始庭审'),
    source('PK_HQ', 'PC 实玩：议会区和初次会面', 'https://www.neoseeker.com/paradise_killer/walkthrough/Syndicate_HQ',
           'firsthand_gameplay', '初次搭 Lydia 的车、法院和法官、Shinji、Carmelina、电话和足浴'),
    source('PK_FILES', 'PC 实玩：人物对话和调查档案', 'https://www.neoseeker.com/paradise_killer/walkthrough/Crime_Case_Files',
           'firsthand_gameplay', 'Lydia 的谈话、Carmelina 的线索、证据更新和对话顺序'),
    source('PK_GATE', 'PC 实玩：起始离岛、天堂门、遗物', 'https://www.neoseeker.com/paradise_killer/walkthrough/Paradise_Gates',
           'firsthand_gameplay', '入岛对话、遗物调查和可选红晶石'),
    source('PK_TALK', 'PC Gamer 采访 Kaizen 开发组', 'https://www.pcgamer.com/how-a-new-indie-studio-created-one-of-the-best-detective-games-ever/',
           'developer_interview', '红晶石、与 Crimson Acid 交换信息、岛上自由移动、升级和快速旅行'),
    source('PK_ITM', 'PC 实玩：Starlight 升级和饮料机', 'https://holdtoreset.com/HOW-TO-GET-ALL-STARLIGHT-UPGRADES-IN-PARADISE-KILLER/',
           'firsthand_gameplay', 'Crimson Acid 的星光升级、Dead Nebula 饮料收集、调查设备'),
    source('PK_GORGE', 'PC 实玩：山谷探索、红晶石和足浴提示', 'https://www.neoseeker.com/paradise_killer/walkthrough/Mountain_Gorge',
           'firsthand_gameplay', '山谷收集、冥想显示可互动项目、地形上下层'),
]
for record in SOURCES:
    record['checked_at'] = '2026-12-01'

SCENES = [
    ('第一次搭车到岛上', '在真实开场比较人物兴趣和自由探索。', (
        ('Lydia 第一次把你送到法院。你先进去听法官怎么说，还是去和外面的 Shinji 搭话？',
         '先找法官，把手里的案子搞清楚|先找 Shinji，想听听他为什么在这儿', 'p r', 'PK_HQ PK_DEV'),
        ('刚走过天堂门，路上看见一件遗物。你先过去看，还是先找能带你进岛的 Lydia？',
         '看一眼遗物，进岛以前也许就有故事|先见 Lydia，想早点看看岛上是什么样', 'c w', 'PK_GATE PK_HQ'),
        ('走出法院后，议会区还不熟。你会先沿路认地方，还是先挑一个档案里的人去见？',
         '沿路走一遍，知道这里有哪些去处|先去见一个人，听听他们自己的说法', 'w r', 'PK_HQ PK_DEV'),
    )),
    ('红晶石先花在哪', '比较路网、信息和收集的投入。', (
        ('找到的红晶石不多。你先开电话亭的快速旅行，还是留给 Crimson Acid 的消息？',
         '先开电话亭，以后来回找人能省些时间|留着买消息，眼下更想知道她听到了什么', 'y p', 'PK_HQ PK_TALK'),
        ('走到议会花园的足浴旁，身上正好够花。你想先开冥想提示，还是存到下次见 Crimson Acid？',
         '开冥想，看看周围漏了哪些能调查的东西|留给 Crimson Acid，留个办法问更具体的事', 'w p', 'PK_HQ PK_GORGE PK_TALK'),
        ('看见一台 Dead Nebula 饮料机，前面也有没开的电话亭。这次红晶石先用在哪？',
         '先买饮料，想看看是什么口味|先开电话亭，回到这片会方便些', 'c y', 'PK_ITM PK_HQ'),
    )),
    ('先看档案还是先找人', '在可变调查顺序中观察验证和交流。', (
        ('Starlight 里刚添了一条 Carmelina 的线索。你先回去找她聊，还是先把有关的几条记录放在一起看？',
         '找她聊，想听她怎么说那件事|先对几条记录，想弄清自己要问什么', 'r p', 'PK_HQ PK_FILES PK_DEV'),
        ('和 Lydia 聊完后，关于 Yuri 的戒指有了新消息。你会先看档案还是接着跟 Lydia 聊？',
         '先在档案里看看这条消息接上了哪段|先继续聊，想听听 Lydia 怎么看这件事', 'p r', 'PK_FILES PK_DEV'),
        ('档案里同时有新人物和新地点。你先跟着一条话找人，还是去现场看一眼？',
         '去见人，想让对方把话讲完整|去现场，想亲眼看看那地方是什么样', 'r w', 'PK_DEV PK_FILES'),
    )),
    ('两个人的说法接不上', '区分现场验证、交流和整理证据。', (
        ('问过 Yuri，又听完 Carmelina 对见面时间的说法。两边还对不上，你下一步怎么查？',
         '把两条说法放在一起，看看具体差在哪|继续走访，听一个还没问到的人怎么说', 'p r', 'PK_HQ PK_FILES'),
        ('同一件事已经有不止一条记录。你先沿着一条查到底，还是先把相关的人都问一遍？',
         '挑一条查到有把握，再换下一条|先把能见到的人见一遍，知道有哪些说法', 'q o', 'PK_DEV PK_FILES'),
        ('从档案转回岛上时，你想到有一处以前只经过。你先回那处看，还是去问刚有新话题的人？',
         '回旧地方，看原来路过时漏了什么|去找那个人，趁线索还记得清楚时问', 'w r', 'PK_DEV PK_FILES PK_HQ'),
    )),
    ('路边的东西会不会改变计划', '区分收藏、识别和继续原计划。', (
        ('你要去见 Carmelina，走到花园刚看到一件遗物。你会先停下看看吗？',
         '停一下，想知道这件东西从哪来|先去见 Carmelina，回来还有机会看', 's q', 'PK_HQ PK_GORGE'),
        ('山谷里刚看到可以拾取的晶石，还能下到没走过的一层。你先去哪边？',
         '先去拿看见的晶石，今天正好缺它|去下面看路，想知道和哪里连在一起', 'g w', 'PK_GORGE'),
        ('冥想后眼前标出好几个可查的地方。你会先找最近的，还是专门走向刚想去的那一处？',
         '找最近的，顺便多查几处|去刚想到的那一处，想把眼前的事做完', 'c q', 'PK_GORGE PK_DEV'),
    )),
    ('升级星光还是查手头的事', '观察为未来买工具和利用现有路径的取舍。', (
        ('Crimson Acid 已经肯卖 Starlight 升级。你先买升级，还是把晶石留给她的线索？',
         '买升级，想自己解开之前看不懂的东西|买我正想问的线索，先把眼前这一段弄清楚', 'i p', 'PK_TALK PK_ITM'),
        ('眼前的调查设备暂时看不懂。你现在去找升级，还是先查另一个已经能问的人？',
         '先找升级，想知道这台设备里有什么|先问那个能问的人，回来再碰这台', 'p r', 'PK_ITM PK_DEV'),
        ('已经买过几种 Dead Nebula 饮料。路过新机器，你会专门去看看，还是继续原来的走访？',
         '走过去，想知道饮料收集还会有什么|先走访，等回程顺路再买', 'c q', 'PK_ITM PK_DEV'),
    )),
    ('搭车或把路走出来', '用岛上实际动线识别熟练度和探索偏好。', (
        ('去议会区的电话亭已经开了，但走过去还能经过山谷。你这一趟准备怎么去？',
         '叫 Lydia 来接，眼下想马上到议会区|走过去，想看看路上有没有之前没注意到的地方', 'q w', 'PK_HQ PK_GORGE'),
        ('人在法院旁，还有一片没走过的区域。你会先打开地图认路，还是沿着眼前的路走一阵？',
         '先看地图，想把会回来的地方记下来|沿眼前的路走，看到什么再临时决定', 'p w', 'PK_HQ PK_DEV'),
        ('山谷里能看到另一片地形，手边的记录也提醒你有话要问。你下一站想去哪儿？',
         '去另一片地形，想知道那里为什么有条路|去回访线索里的人，今天想先问清这件事', 'w r', 'PK_GORGE PK_FILES'),
    )),
    ('要开庭了吗', '区分接受现有结论、继续核对和收完支线。', (
        ('法官已经可以开庭，还有一条线索没走完。你现在开庭，还是再出去一趟？',
         '现在开，想看看手里这些证据能说明什么|再出去，想先把最后这条线索查完', 'f p', 'PK_DEV PK_HQ'),
        ('你已经有一套能说得通的解释，另外还记着一位没问完的人。你会先向法官陈述吗？',
         '先陈述，愿意对目前的判断负责|再去见那位，想听听有没有漏掉他的说法', 'q r', 'PK_DEV PK_FILES'),
        ('到法院后才发现档案里还有两条没接上的记录。你愿意先听出现有版本，还是再回去看记录？',
         '先看看现有的判断能讲到哪|在法院前再对一遍，想把说不准的地方弄清楚', 'f p', 'PK_DEV PK_HQ'),
    )),
    ('岛上最想重见的人', '回顾人物联系与故事信息。', (
        ('回想接案当天，最想再听的是 Lydia 在车上的话，还是法院外 Shinji 的话？',
         'Lydia，那一趟让我开始在意岛上的人|Shinji，记得他的说法跟别人很不一样', 'r s', 'PK_HQ PK_GATE'),
        ('几次回去见 Carmelina 后，你最记得她本人，还是原来几条记录终于接上的那一刻？',
         '记得她本人，尤其是说起自己时的语气|记得记录接上，才明白应该把哪几句放一起', 'r p', 'PK_HQ PK_FILES'),
        ('从 Crimson Acid 那里听过消息后，最吸引你的是认识她，还是花出去的晶石真的换到一条线索？',
         '认识她，想起她怎样对待每个提问的人|换到线索，手里的资源终于有了具体用处', 'r g', 'PK_TALK PK_ITM PK_FILES'),
    )),
    ('第一次把旧线索接上', '回顾推理、信息管理和交流。', (
        ('Starlight 上原来分开的两条终于有联系时，你还记得当时是怎么发现的吗？',
         '翻记录时对出来，最记得自己抓到的那个差别|问到新回答时反应过来，最记得那个人当时怎么说', 'p r', 'PK_DEV PK_FILES'),
        ('回想一次买到 Starlight 升级后的调查，你最想再体验解开旧设备，还是拿着新工具去新地方？',
         '遇见旧设备，这次终于能看懂|去没到过的地方，看看新工具还用得上在哪', 'p w', 'PK_ITM PK_DEV'),
        ('回想第一次看懂一个人说漏的地方，你更想重读自己的档案，还是重听那场谈话？',
         '读档案，看后来是哪几条互相印证|重听谈话，想留意当时错过的停顿或语气', 'p s', 'PK_DEV PK_FILES'),
    )),
    ('最惦记岛上的什么', '回顾收藏、观察和环境记忆。', (
        ('记得上岛后拿到的早期遗物。你最想重看遗物本身，还是走一遍发现它的那段地方？',
         '重看遗物，想知道自己当时为什么收下它|重走那段地方，最记得怎么碰巧看到它', 'c w', 'PK_GATE PK_DEV'),
        ('在山谷试过冥想提示后，更想重温的是看见一片标记，还是沿着旧的路慢慢找？',
         '看见标记，原来眼前还有这么多能查|沿旧路慢慢走，一处处看出自己以前怎么漏的', 'f p', 'PK_GORGE'),
        ('买过几种 Dead Nebula 饮料后，你回岛先想找遗漏的口味，还是回原来最爱待的一片？',
         '找遗漏的口味，想收齐以前没见过的几种|去最熟的地方，想再听听那里放的音乐', 'c a', 'PK_ITM PK_PC'),
    )),
    ('回岛会从哪里开始', '比较重审线索、回访和漫游。', (
        ('开过一次庭之后，再从头来，你最想先核对上次保留的疑点，还是换一条路线走访？',
         '先核对疑点，想知道手里曾经少了哪条|换路线走访，想看到先遇到别的人会怎样', 'p i', 'PK_DEV PK_FILES'),
        ('如果重新来到议会区，你最想回法院看自己会怎么陈述，还是去把没聊到底的人问完？',
         '想试试这次怎么把手头的证据说出来|想问完以前没聊到底的人', 'p r', 'PK_DEV PK_HQ'),
        ('想起最后回到法院前在岛上走的那段路，你更愿意重做结案，还是再留些时间四处逛？',
         '重做结案，想重新衡量哪一段最能说服自己|留时间四处逛，舍不得几片岛上的景色', 'p a', 'PK_DEV PK_GORGE'),
    )),
]

PACKS = [pack('paradisekillerpc285', '天堂杀手', ['steam-1160220'],
              'Steam PC《天堂杀手》单人本体 · 岛上调查、资源与庭审',
              [three_situations(number, topic, purpose, *scenarios)
               for number, (topic, purpose, scenarios) in enumerate(SCENES, 1)],
              notes=('只使用玩家在虚构岛屿中已经见过的对话、收藏、界面和选择时机。',
                     '角色保留英文拼写和常见简称，便于不同语言版本辨认。'))]
