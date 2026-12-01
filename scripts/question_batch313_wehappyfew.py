"""We Happy Few, Compulsion Windows final base campaign and Arcade."""

from question_authoring import pack, source, three_situations

TA = 'https://www.trueachievements.com/game/We-Happy-Few/walkthrough/'
SOURCES = [
    source('WHF_PC', 'Compulsion Windows 正式本体', 'https://store.steampowered.com/app/320240/?l=schinese',
           'official_product', '惠灵顿威尔斯、复古未来美术、三位主线人物与不同区域'),
    source('WHF_STORY', 'Compulsion 原作故事预告', 'https://www.youtube.com/watch?v=jlStNvR2fY4',
           'firsthand_gameplay_video', 'Arthur、Sally 与 Ollie 三章、城镇美术、Jack 电视与社会故事'),
    source('WHF_RELEASE', 'Compulsion Windows 1.7 至 1.9 公告', 'https://steamcommunity.com/app/320240/allnews/',
           'developer_patch_notes', '1.9 各章节、无新资料片内容的游戏本体和自由模式'),
    source('WHF_ARC', 'Compulsion 免费街机模式正式公告',
           'https://steamcommunity.com/games/320240/announcements/detail/1809791405947860655',
           'developer_patch_notes', 'Sandbox 地图自定义与 Survival 最终目标、独立于本体剧情的入口'),
    source('WHF_PROL', 'PC 序章档案审查桌实玩', 'https://www.neoseeker.com/we-happy-few/walkthrough/Prologue',
           'firsthand_gameplay', 'Arthur 的报纸审批与删改、办公室、同事留言'),
    source('WHF_A', '正式版 Arthur 地区、报纸和出场', TA + '3',
           'firsthand_gameplay', '三篇不同报纸、同事办公室、花园区、铁路站、旧物回忆'),
    source('WHF_S1', '正式版 Sally 公寓、屋内及委托实玩', TA + '6',
           'firsthand_gameplay', 'Sally 的第二章、Gwen、公寓、支线、唱片、店主与任务列表'),
    source('WHF_S2', '正式版 Sally 章节后段实玩', TA + '7',
           'firsthand_gameplay', 'Faraday 的住处、Helen 与唱片、Gwen 的最后一段、公寓存档'),
    source('WHF_O', '正式版 Ollie 出场、纪念物与 Jack 录影', TA + '8',
           'firsthand_gameplay', 'Margaret 的人偶和照片、Victoria、Jack 俱乐部和最后的录影'),
    source('WHF_MASK', 'Windows 正式本体游戏内收集索引',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=1537870241',
           'firsthand_gameplay', '笑脸面具、Prudence 便条、Jack 节目目录、可加载存档条件'),
    source('WHF_JACK', '本体广播与面具首次实况录像', 'https://www.youtube.com/watch?v=pM2CoadAxCo',
           'firsthand_gameplay_video', '三章场景、收集界面、故事片段与城市电话亭、电视画面'),
    source('WHF_SOFF', 'Compulsion 与 Xbox 正式 Sally 试玩', 'https://www.youtube.com/watch?v=RghNkOAI4_8',
           'firsthand_gameplay_video', 'Sally 日常、不同的面貌、同场事件不同角度和本体身份'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'

SCENES = [
    ('档案室的新闻先怎么读', '看选择如何理解这座城的档案。', (
        ('Arthur 的旧报纸审查桌上摆着新一份稿。遇到听上去让城里难堪的新闻，你会批准，还是删掉？',
         '批准，想保留这座城没讲出来的一面|删掉，想看看照部门规矩做下去哪儿会露出破绽', 'r p', 'WHF_PROL WHF_A'),
        ('新一页印着组织庆祝的新闻，你先细看正文再决定，还是按照 Arthur 平时的工作节奏点过去？',
         '看正文，普通新闻里也可能认出某个旧人|照常往下，想先看他这一天会遇见什么事', 'p s', 'WHF_A WHF_PROL'),
        ('序章办完 Arthur 自己桌上的事，还能去看同事办公室的报纸。你先过去，还是沿走廊推进？',
         '去同事桌前，想知道他处理的是些什么|往前走，想看看办公室外面的情况有什么不同', 'r w', 'WHF_PROL WHF_A WHF_MASK'),
    )),
    ('跟着 Arthur 在花园区走哪边', '比较人物线索和街区探索。', (
        ('Arthur 到了花园区，主任务已经指向下一站。你顺着任务走，还是先找找房子里可能留下的字条？',
         '往主任务去，想先知道 Percy 的消息怎么接下去|先逛房子，这里还有人生活过的痕迹想看看', 's w', 'WHF_A WHF_MASK WHF_STORY'),
        ('旧车站会遇见 Ollie，这一带还没看完。你先去见他，还是在花园区多绕一段？',
         '先见他，想知道他记得 Arthur 的哪些事|再绕一段，想看看之前那些房子和路通到哪', 'r w', 'WHF_A WHF_STORY WHF_JACK'),
        ('地图上有个刚接到的额外委托，手头主线也已标出地点。你是先和委托人谈完，还是先去主线？',
         '先谈完，想知道街上这些人还在为什么事发愁|去主线，前面的人说到一半还想往下听', 'r q', 'WHF_A WHF_PC'),
    )),
    ('Sally 出门前把时间留给谁', '看游戏里的角色责任与任务节奏。', (
        ('Sally 刚回公寓，Gwen 的提示还在，手上也有可以回报的任务。你先去哪个房间或地点？',
         '去 Gwen 那里，想把屋里的这一段先安顿下来|先回报任务，进度一更新就知道回来再忙什么', 'r q', 'WHF_S1 WHF_S2 WHF_SOFF'),
        ('第二章里已经出现为公寓添置装置的委托。预算刚凑起来，你先办这件，还是留钱把当前跑的事办完？',
         '先办公寓那件，想腾出以后在屋里和街上走的余量|先留钱，眼下跑了一半的事比较想做完', 'y q', 'WHF_S1 WHF_SOFF'),
        ('又回到 Sally 的公寓，能去看看 Gwen，也能先翻任务列表。你进屋以后先做哪个？',
         '去看 Gwen，想先把在她身边的时间留出来|先翻列表，想看清第二天还要往哪几个地方走', 'r y', 'WHF_S1 WHF_SOFF'),
    )),
    ('Sally 的街上委托要走到哪', '看人物支线、收藏和剧情。', (
        ('Faraday 的住所那条支线已开启。你先继续找 Helen 想听的唱片，还是回公寓走 Sally 的主线？',
         '去找唱片，想知道 Helen 为什么想听它|回公寓，想先把 Sally 这一天后面的事走完', 'r q', 'WHF_S1 WHF_S2'),
        ('拿到 Unicorn Song 唱片时，手上还有别的差事。你先把唱片送给 Helen，还是先往另一项任务走？',
         '先送，想亲眼看看她拿到以后是什么反应|先办另一项，手上的东西已经找到，回来再交也行', 'r y', 'WHF_S2'),
        ('Sally 屋里的唱机上有一张唱片，出门的差事也接好了。你会停一下收那张唱片，还是直接动身？',
         '停一下收好，屋里的东西也想记下来|直接出门，对她接下来会见到谁更好奇', 'c s', 'WHF_S1 WHF_S2 WHF_SOFF'),
    )),
    ('Ollie 面前的记忆物件', '比较阅读线索、人物过去和推迟探索。', (
        ('Ollie 的住处放着 Margaret 的玩偶和照片。你在出门前先看哪件？',
         '先看玩偶，想知道他为什么一直留着这份东西|先看照片，想把他记忆里的那个人认出来', 's r', 'WHF_O WHF_JACK'),
        ('到了 Jack 俱乐部，周围还有和他有关的物件，你也能沿任务去往下一个地点。先做哪个？',
         '先多看一圈，屋里的东西可以和以前的电视画面对上|继续，想先看到 Ollie 这一章后来怎么收束', 'p s', 'WHF_O WHF_MASK'),
        ('Ollie 拿到 Jack 最后一盘录影了。你想先看它，还是把所在房间前后再看一遍？',
         '先看录影，想现在就知道这几个人到底怎么认识的|再看看房间，想知道这段录影是在什么地方留下的', 's w', 'WHF_O WHF_JACK'),
    )),
    ('什么线索该回头拿', '区分面具、笔记和广播带来的线索。', (
        ('路过一张发光的破笑脸面具，前面的任务也能继续。你会停下收回忆，还是先走眼前的事？',
         '停下，想知道这片地方和角色的过去有什么关系|继续，想先把手头的人物故事听完', 'r q', 'WHF_MASK WHF_JACK'),
        ('收集里还有 Prudence 的一张便条没看过，Jack 电视节目也少几档。你用旧存档先去补哪件？',
         '找便条，想把她这条线拼全一点|补节目，想听听这座城在电视上怎么讲自己', 'p c', 'WHF_MASK WHF_JACK'),
        ('同一章里一边有回忆面具，一边电视正播 Jack。路过时你先停在哪？',
         '面具这边，想听人物记得的版本|电视那边，想看看同一座城让所有人听到什么', 'r a', 'WHF_MASK WHF_JACK WHF_STORY'),
    )),
    ('开故事还是进街机', '比较生成环境、故事和跨档记录。', (
        ('主菜单可以继续故事，也能开街机里的沙盒。今天只玩一会儿，你点哪个？',
         '继续故事，还想知道角色下一回怎么聊|开沙盒，想用不同的城镇设定看看会生成什么', 's i', 'WHF_ARC WHF_RELEASE'),
        ('在沙盒设定里能调地图大小。你要更小的街区慢慢看，还是让地图多留几条能去的路？',
         '选小图，想把住处附近那一片先走熟|选大图，看到远处还有没去过的地方比较有劲', 'h w', 'WHF_ARC'),
        ('街机的生存目标和沙盒都已能打开。你这回选有明确目标的一局，还是改几个设置随便走走？',
         '做有目标的一局，想知道这套规则能走多远|改设定随便走，看看换几项之后世界会长什么样', 'q i', 'WHF_ARC WHF_RELEASE'),
    )),
    ('一份旧存档接到哪里', '看主线推进、章节续玩及已经看过的收集。', (
        ('你还留着 Arthur 一份办公室的旧存档，另一个已经到了花园区。现在只想看一小段，开哪个？',
         '办公室，想再完整看一次新闻怎么引出回忆|花园区，想走一段开头那些楼里看不到的街', 'p w', 'WHF_A WHF_PROL WHF_MASK'),
        ('已经有过 Sally 的公寓档。在选单里你继续当前差事，还是读进公寓的旧档重走她刚出场的那段？',
         '继续当前，想快一点看到还没玩过的部分|重走出场，熟了以后想再看看她开头在忙什么', 'q r', 'WHF_S1 WHF_SOFF WHF_MASK'),
        ('Ollie 有份存档还没听 Jack 最后的录影，另有一份已经过了。你想回到真相揭开前，还是沿之后继续？',
         '回揭开前，看看以前有没有早一点的迹象|往后玩，想顺着知道这件事的人再多看一段', 'p s', 'WHF_O WHF_MASK'),
    )),
    ('哪一块让你一下想起这座城', '回看不同街区与视听细节。', (
        ('提到惠灵顿威尔斯，你先想起彩色街里的整齐招牌，还是花园区那几条旧路的颜色？',
         '彩色街，窗户和招牌亮起来的样子很难忘|花园区，刚从办公室出来见到它时特别不一样', 'a w', 'WHF_PC WHF_STORY WHF_A'),
        ('原作里能看见反复播放的 Jack 节目。回想这座城时，你更记得节目里的脸，还是家家灯亮起来的样子？',
         'Jack 的脸，好几条街和几栋屋子都是同一个人在说话|亮着的房子，单看街景就带着游戏里的怪劲', 'a w', 'WHF_STORY WHF_JACK'),
        ('重看 Arthur 的序章，你更在意档案桌上经过的纸，还是画面突然不再像平时那样亮的时候？',
         '纸，人物的过去正好从一份老东西里露出来|颜色变掉那会儿，第一遍就是这里让我觉得不对劲', 's a', 'WHF_PROL WHF_STORY'),
    )),
    ('Sally 那一章后来怎么想', '回看角色日常、关系和同城的另一面。', (
        ('Sally 那一章打完以后，你更想起她回公寓看 Gwen，还是想起她拿着唱片去和 Helen 说话？',
         '回公寓那段，看到她当着 Gwen 的样子才觉得认识她|送唱片那段，这座城里这些来往我都舍不得错过', 'r o', 'WHF_S1 WHF_S2 WHF_SOFF'),
        ('前后两章里 Arthur 和 Sally 见面。重看时想从 Arthur 怎么理解开始，还是看 Sally 后来记得的那一遍？',
         '先看 Arthur，他一开始就没把很多话说出来|先看 Sally，想看同一段在她那里为什么味道不同', 's r', 'WHF_STORY WHF_SOFF WHF_S1'),
        ('Sally 最后走到离开公寓的那一段。你记得的是终于能往城外继续，还是她一路把 Gwen 留在心上的样子？',
         '去城外那一刻，总在这座城里绕的人终于有去处|记得 Gwen，她做每件事都得把这个孩子算进去', 'w r', 'WHF_S2 WHF_SOFF'),
    )),
    ('Ollie 听到真相以后', '回看物件铺陈、人物和消息的分量。', (
        ('Jack 最后那份录影揭开了 Margaret 的事。回想时你先想到的是录影那一刻，还是早先在 Ollie 家的那些旧物？',
         '先想到录影，听完好几个角色一下都得重新看|先想到那些旧物，原来最早就摆着他不愿想的事', 's p', 'WHF_O WHF_JACK'),
        ('Ollie 的结尾把望向城里的人和 Jack 的声音放在一条线上。你更想回看个人往事，还是城里的人如何听见消息？',
         '回看个人往事，想知道 Ollie 为什么信了那套回忆|看城里的反应，想知道一个人说出来以后外面是怎样', 'r s', 'WHF_O WHF_STORY'),
        ('Ollie 去找 Victoria，后面又进了 Jack 俱乐部。你更想重看两个人怎么聊，还是认一认城里给 Jack 留下的东西？',
         '重看谈话，想听听他们各自是怎么记得这座城的|回俱乐部，想起自己以前看电视时没留意到的东西', 'r w', 'WHF_O WHF_JACK'),
    )),
    ('把哪段留给下一次', '回看完成故事、收藏分支和自由玩法。', (
        ('三章都看过后，你最愿意重开的是 Arthur 的档案室，还是 Ollie 面对最后录影的那章？',
         '回档案室，想看看第一段最早给了什么线索|重开 Ollie，想从已经知道最后答案的角度再看一遍', 'p s', 'WHF_PROL WHF_O WHF_MASK'),
        ('普通战役收了不少旧档案，也试过街机的沙盒。回到游戏时，更想补看 Jack 节目，还是开一张不同设定的小镇？',
         '补节目，把当年略过的几个时段看一下|开新地图，看看熟悉的城换布局之后会是什么感觉', 'c i', 'WHF_MASK WHF_ARC'),
        ('如果只留一段让没玩过的人认识这作，你愿意给他看 Sally 在公寓的一天，还是 Arthur 在审查桌上处理报纸？',
         '公寓那天，她在街上和在家里的样子会让人好奇|报纸审查，一上来就能看见这座城的规矩', 'r p', 'WHF_S1 WHF_PROL WHF_STORY'),
    )),
]

PACKS = [pack(
    'wehappyfewpc313', '少数幸运儿', ['steam-320240'],
    'Compulsion Windows Steam 正式本体 1.9，Arthur、Sally、Ollie 三章及免费的 Arcade。',
    [three_situations(number, name, purpose, *scenarios)
     for number, (name, purpose, scenarios) in enumerate(SCENES, 1)],
    notes=('限定本体的章节、虚构审批、收集、人物与选单。路线和旧存档按玩家实际已有的内容出现。',
           '中文社区通称为《少数幸运儿》；PC 商店语言以 Steam 本体为准。'),
)]
