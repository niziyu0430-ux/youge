"""Clock Wizard Games Demonologist, native Windows app 1929610."""

from question_authoring import pack, source, three_situations


STORE = 'https://store.steampowered.com/app/1929610/Demonologist/?l=schinese'
GUIDE = 'https://steamcommunity.com/sharedfiles/filedetails/?id=2956412342&l=brazilian'
FAQ = 'https://steamcommunity.com/app/1929610/discussions/0/3777994452122073738/'
OCT = 'https://steamdb.info/patchnotes/26135856/'
NEWS = 'https://steamcommunity.com/app/1929610/announcements/'

SOURCES = [
    source('DEMON_WIN', 'Clock Wizard Games Steam Windows · Demonologist', STORE, 'official_store',
           '2023 本体、官方简中介绍使用恶魔学家、原生单人或多人和局内超自然故事。'),
    source('DEMON_LOBBY', 'Steam 本体 Windows 亲玩 · 大厅三个桌面显示', GUIDE, 'firsthand_gameplay_reference',
           '选任务地点、难度、准备、购物、已选物品、局内显示。只用至今仍可验证的界面。'),
    source('DEMON_BASE', 'Steam Windows 本体亲玩 · 住所与定制', GUIDE, 'firsthand_gameplay_reference',
           '默认住所、酒吧式住所、灯塔、音乐、家具和衣物选择。只用本人已取得的房间或布置。'),
    source('DEMON_JOURNAL', 'Clock Wizard Games · 游戏日志和超自然类型', FAQ, 'developer',
           '选择对应类型、游戏线索、团队与单人，以及日常页面。避免版本变动的具体键位。'),
    source('DEMON_TOOLS', 'Steam Windows 亲玩 · ESG、画架和灵视', GUIDE, 'firsthand_gameplay_reference',
           '游戏内 ESG 演出、画架可能记录超自然画面、玻璃和观察的游戏反馈。仅采用游戏元素。'),
    source('DEMON_MAP', 'Steam 2026 原生 PC 地图成就',
           'https://steamcommunity.com/profiles/76561198432805459/achievements/1929610',
           'firsthand_gameplay_reference', '废弃屋、旋风街、医院、Kurosawa House 本体实际游玩。'),
    source('DEMON_OCT', 'Clock Wizard Games 2.3 · 新地图与游戏教学', OCT, 'publisher_update',
           'Darkwood Junction、Temple 住所、专用教学地图实际已加入。'),
    source('DEMON_AUDIO', 'Clock Wizard Games · 游戏内文字与声音输入',
           'https://steamcommunity.com/app/1929610/discussions/0/6169410450143312093/?ctp=3&l=danish',
           'publisher_update', '已发布文字输入对应游戏语音反应；未开启麦克风的玩家选适用界面，不要求特定键位和咒词。'),
    source('DEMON_TEMPLE', 'Clock Wizard Games 11 月正式更新 · Temple 与教学', NEWS, 'publisher_update',
           'Temple 住所音效，教学图与随机列表分开，普通游戏场景的多人语音界面。',
           '排除公告中未开放的酒店和只在特定日期展示的物件。'),
    source('DEMON_ZHC', '中文本体实机 · 恶魔学家', 'https://www.youtube.com/watch?v=NX6YsDHnaU8',
           'chinese_gameplay_community_usage', '中文玩家的《惡魔學家》、废弃屋和多人画面；对应同一 Windows 商品。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('选今晚第一场地点', '用已经上线的地图、教学和场景稳定性安排初始动作。', (
        ('《恶魔学家》已经能选废弃屋和旋风街。今天你会先回熟悉的废弃屋，还是换一处看看装饰和声音？',
         '回废弃屋，可以在熟地图里留意上回没见到的|换旋风街，进到不认识的房子里比较吸引我', 't w', 'DEMON_MAP DEMON_LOBBY'),
        ('以前玩过废弃屋，更新后又有专门的教学图。你会先去走一遍新教学，还是按原来的节奏开一场？',
         '看教学，想看看现在进关前能练哪些东西|照原来开，在我熟的房间里最容易玩开', 'p t', 'DEMON_OCT DEMON_MAP'),
        ('地图页上 Darkwood Junction 和医院都能选。你今晚想看看新地方，还是先去已经发生过几次有意思的医院？',
         '开 Darkwood Junction，想见到还不知道是什么的画面|回医院，自己已经玩过几次还没看腻', 'w h', 'DEMON_MAP DEMON_OCT DEMON_LOBBY'),
    )),
    ('在出发前的三个屏幕之间', '比较先看配置、队友和地点的意愿。', (
        ('大厅屏幕已经选中旋风街。你会先看本局物品有没有带齐，还是跟朋友确认想选哪个难度？',
         '先看物品，知道菜单里放了什么再决定怎么开|先问伙伴，今晚玩得舒服更取决于他们想试什么', 'y o', 'DEMON_LOBBY DEMON_MAP'),
        ('朋友第一次跟你进《恶魔学家》大厅。确认准备前，你先带他看看几个屏幕，还是用熟地图直接开？',
         '先陪他看一遍，想让他也能选自己最想试的|先选熟图，在具体关卡里比看界面容易说明白', 'o t', 'DEMON_LOBBY DEMON_WIN'),
        ('自己开一场，准备屏幕还可以换难度。你会沿用上回的难度，还是选另一个试试这次的感觉？',
         '沿用上回，想再看看刚学会的几样东西|试别的难度，同一个地方换条件也许会好玩', 't i', 'DEMON_LOBBY DEMON_WIN'),
    )),
    ('要先填日志还是去继续看', '将游戏记录页与未知线索和同伴反馈联起来。', (
        ('看到画架上有游戏里的图案，你会先记进日志，还是去问一下同伴刚才看到的样子？',
         '先记日志，几种线索放一起比较清楚|先问同伴，想听听他看到的和我的是否一样', 'p o', 'DEMON_TOOLS DEMON_JOURNAL DEMON_WIN'),
        ('日志里还剩几种可能的灵体。你先比一遍已经勾过的线索，还是留回头再看，先去走没到过的房间？',
         '先比一遍，喜欢搞清楚为什么游戏还留了几个候选|接着走，下一间有没见过的东西才想先看', 'p w', 'DEMON_JOURNAL DEMON_LOBBY'),
        ('场内日志还能翻今天的其它目标。已经记好了灵体类型，你先把本局结果选定，还是留点时间看额外目标？',
         '先把结果选好，这一场想把手头做完的事落下|看额外目标，想知道除了已经发现的还有没有什么', 'q w', 'DEMON_JOURNAL DEMON_LOBBY'),
    )),
    ('喜欢用哪一种游戏里的变化', '在角色携带与房间中的视觉差异取舍，不要求现实做法或路线。', (
        ('画架和 ESG 都拿得到。你先拿大画架看会不会有新的画，还是想先看 ESG 出现的影像？',
         '先画架，我想知道这一局会认出什么图|先 ESG，比较想看那个突然一下的游戏效果', 'a f', 'DEMON_TOOLS DEMON_JOURNAL'),
        ('上一场专门在画架上等过，这次可以换另一样没用熟的工具。你会继续画架，还是先看看新工具？',
         '继续画架，今天想认清上次那种图案|先看新工具，想知道这回游戏会用什么方式给反馈', 't i', 'DEMON_TOOLS DEMON_LOBBY'),
        ('带的灵视玻璃和画架都还能用。现在你想继续看一项自己熟悉的提示，还是换工具感受它的画面？',
         '留熟的，这一局想把已经抓到的感觉弄明白|换一个，我喜欢每次看到点上次没有的效果', 'p i', 'DEMON_TOOLS'),
    )),
    ('要用游戏声音还是按自己节奏', '展示语音与文字游戏交互，无现实操作。', (
        ('这局游戏既可以用语音输入，也能点文字方式。你会自己开口，还是用文字看看房间有没有游戏内的变化？',
         '自己开口，听见声音时我比较容易进入场景|改成文字，想按自己的节奏留意游戏反馈', 'r f', 'DEMON_AUDIO DEMON_JOURNAL'),
        ('玩过有声音的游戏互动以后，换到 Kurosawa House。你会先听一圈房子的环境声，还是先找自己上回见过的景象？',
         '先听，这张地图最想看看声音给了什么感觉|先去看熟景象，到那个位置才记得上次是怎么玩的', 'a t', 'DEMON_MAP DEMON_ZHC DEMON_LOBBY'),
        ('两个人在医院一队时，游戏内能直接聊。你想在进图前先约好谁看哪样游戏提示，还是进图顺着手头看到的再聊？',
         '先说一下，等会儿两个都知道各自想看什么|看到了再聊，喜欢一路发现了东西随时叫对方看看', 'y o', 'DEMON_WIN DEMON_LOBBY DEMON_TEMPLE'),
    )),
    ('住处和衣服先动哪里', '用实际安全屋、服装和装修比较在下一场前的兴趣。', (
        ('这次开房，自己已经解锁灯塔和 Temple 住所。想让朋友先看新的 Temple，还是回大家熟悉的灯塔等人？',
         '开 Temple，想让他们也进来看看新布景|去灯塔，大家进来就知道喜欢在哪里集合', 'a o', 'DEMON_BASE DEMON_OCT DEMON_TEMPLE'),
        ('还在酒吧式住所，队友没准备完。你会先换大厅里的装饰，还是挑一件角色已经有的新衣服？',
         '先搭装饰，喜欢把等待的地方慢慢布置出来|先换衣服，好久没把这个常用角色改个样子', 'b a', 'DEMON_BASE DEMON_LOBBY'),
        ('灯塔这局刚有人加入。你会带他看看你摆好的房间，还是先去选地图的屏幕，让他挑要去的地方？',
         '先带他看，熟人来了想让他认一认我最近改了哪处|先选图，他先挑会比较快玩到心里想的', 'a o', 'DEMON_BASE DEMON_LOBBY'),
    )),
    ('这一局打算在什么时候结束', '比较收尾、再看一处及实际已经出现的反馈。', (
        ('医院那一局已经记好灵体类型，队友提议再留一会儿看另一条可选目标。你会留下，还是先收尾？',
         '愿意留下，他们看见的事我也想去看看|先收尾，这次想先知道自己的判断怎么样', 'o f', 'DEMON_JOURNAL DEMON_MAP DEMON_LOBBY'),
        ('旋风街出来后有结算能看。你会先对照本局结果，还是请朋友下一局换到一个他们很熟的图？',
         '先看结果，想知道这次日志里猜的有没有对上|让朋友挑图，他以前看到的场景我也想看看', 'f o', 'DEMON_JOURNAL DEMON_MAP'),
        ('从那次单人废弃屋出来后，下一局你会先回来照原计划再看一遍，还是把今晚第二场留给不同的图？',
         '回来看看，上一场有两处画面还想多留意|换别处，一晚能见到两个不同的环境更好玩', 't w', 'DEMON_MAP DEMON_LOBBY'),
    )),
    ('学会一项以后下一轮做什么', '限定游戏内教学和已解锁试玩的可选择内容。', (
        ('刚走完《恶魔学家》的教学。你会再进去认一遍日志和常用装备，还是去废弃屋自己开始一场？',
         '再认一遍，现实时间不多，先把界面看熟更顺|进废弃屋，想看看第一次真正进图有什么不一样', 't w', 'DEMON_OCT DEMON_JOURNAL DEMON_MAP'),
        ('Darkwood Junction 玩过一次后，屏幕上已经能切回医院。你想留在新图多看一眼，还是带熟工具回医院玩？',
         '再看新图，上一回有一点场景变化还想认清|回医院，想用自己顺手的东西比比这回什么感觉', 'w t', 'DEMON_OCT DEMON_MAP DEMON_LOBBY'),
        ('朋友第一次进来时可以先看教程。你会等他走完教学再组队，还是在大厅先聊聊上一局各自遇到了什么？',
         '先让他有时间看完，自己熟悉节奏以后一起玩会从容|先在大厅聊聊，这些房间有别人讲给我听就很有意思', 'h o', 'DEMON_OCT DEMON_WIN DEMON_LOBBY'),
    )),
    ('这款游戏哪一间最容易认出来', '以具体地图、声音和细节记录兴奋点。', (
        ('回想废弃屋时，你先想到那个熟悉的开场房间，还是第一次从那里看见的奇怪变化？',
         '想到开场，一进去就知道跟别的图感觉不同|记得第一次变化，没想到房间会自己变成那样', 'h f', 'DEMON_MAP DEMON_ZHC'),
        ('医院和旋风街都玩过。你更记得某处声音把注意力拉过去，还是走熟后自己已经能认清房间？',
         '记得声音，画面还没看到就先听出来哪里有事|记得认清房间，从乱走到会记自己的路比较好玩', 'a y', 'DEMON_MAP DEMON_LOBBY'),
        ('第一次去 Darkwood Junction，你更记得突然变化的画面，还是惦记之前还没走熟的房间？',
         '记得画面，最有意思的是没有预想到它怎样出现|还想看地图，过了一局也没有认完那个地方', 'f w', 'DEMON_OCT DEMON_LOBBY'),
    )),
    ('日志里哪一刻让你满足', '从游戏日志正确反馈和玩家之间的交流回顾。', (
        ('把画架那一项填进日志后，你最喜欢听队友也说看到了，还是喜欢日志上的候选项变得清楚？',
         '喜欢同时看到，有人确认后特别想聊刚才那一下|喜欢看懂日志，几条对上以后终于有一个说得通', 'o p', 'DEMON_TOOLS DEMON_JOURNAL'),
        ('很久以后想起 ESG，你更记得画面出现时那一点动静，还是看懂这个反馈在表里算什么？',
         '记得画面，出现时整个环境都显得不同|记得看懂以后，原来一直等的结果终于能写下', 'a p', 'DEMON_TOOLS DEMON_JOURNAL'),
        ('有一场你们的日志到很晚才填齐。后面让你愿意重来的，是自己慢慢有了头绪，还是听见彼此发现的当下？',
         '更想再体会有头绪的时候，条目能一件件接上|更想跟那几个人再玩，大家忽然都看明白时很热闹', 'p o', 'DEMON_JOURNAL DEMON_WIN'),
    )),
    ('在出发以外还会做什么', '用本作实际住所、选择装饰和伙伴反馈。', (
        ('你买过大厅的一件摆设。现在想起它，你更喜欢游戏里终于有个自己熟悉的处所，还是喜欢给朋友看之前的变化？',
         '有自己的处所，有时只想进来先停一下|让朋友看，他们来了才注意到我换过东西', 'h o', 'DEMON_BASE DEMON_LOBBY'),
        ('玩完以后回到灯塔时，你最常留意自己后来搭出来的颜色，还是这座住所回来的时候感觉很熟？',
         '颜色，喜欢这个地方有种自己挑出来的样子|熟悉感，不选下一关也想在这里待一会儿', 'a h', 'DEMON_BASE DEMON_MAP'),
        ('回想 Temple，你更记得不一样的背景声，还是队友进图前都聚在这里？',
         '记得背景声，一听就觉得今天开的不是常去那间|记得大家都在，后来分散出发前这一刻最轻松', 'a o', 'DEMON_OCT DEMON_TEMPLE DEMON_WIN'),
    )),
    ('什么会让自己再开一场', '比较独处的进展和多人经历，保留实际玩家偏好。', (
        ('第一次知道可以在《恶魔学家》单人时，你后来愿意回来是想自己读懂日志，还是喜欢房间的声光气氛？',
         '为了读懂日志，好几项自己对上的感觉最好|为了场景，关掉对话以后还能听到的动静很难忘', 'p a', 'DEMON_WIN DEMON_JOURNAL DEMON_ZHC'),
        ('回想和人玩 Kurosawa House，你先想起队友突然聊起来的那个场景，还是自己在这一局发现的一处日常布置？',
         '想起那次大家说的话，有人跟我一起见到才特别|想起布置，这个地方做到和其它地图一点都不像', 'o a', 'DEMON_MAP DEMON_WIN'),
        ('回看上次收尾的经历，你更想留一局把原先没有认清的地方看清，还是等熟人上线再一起选图？',
         '我先去走一局，已经惦记那张图的某个位置很久|等到熟人，换到哪张图都能先好好聊上一会儿', 'w o', 'DEMON_MAP DEMON_LOBBY DEMON_WIN'),
    )),
]


PACKS = [pack(
    'demonologistpc', '恶魔学家', ['steam-1929610'],
    'Clock Wizard Games Windows 本体及截至 2026-12-01 的实装场景，单人和已体验的合作均可。',
    [three_situations(number, topic, purpose, *variants)
     for number, (topic, purpose, variants) in enumerate(SCENES, 1)],
    notes=(
        '只问游戏日志、地图、超自然虚构家具以及曾玩过的人物互动。没有真实仪式操作或现实危险行动。',
        '不采用公告尚未上线的酒店、特定日期才开放的对象或别款同类作品。',
    ),
)]
PACKS[0]['sources'] = SOURCES
