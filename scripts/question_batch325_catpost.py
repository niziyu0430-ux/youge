"""Original native PC base-game questions for Cat Mail Co."""

from question_authoring import SIGNALS


STORE = 'https://store.steampowered.com/app/4380490/Cat_Mail_Co/?l=schinese'
PLAYED = 'https://www.pcgamer.com/games/sim/ive-helped-100-cats-mail-parcels-in-cat-mail-co-which-is-why-i-can-safely-say-its-one-of-the-best-management-sims-ive-played-in-a-very-long-time/'


def announcement(gid):
    return f'https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/{gid}'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'CATMAIL_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 正式本体 · 猫咪邮政 / Cat Mail Co.', STORE,
           'Maracas Studio 正式发行 2026-07-09；官方简中名猫咪邮政、原名 Cat Mail Co.，Windows 单人和最多四人联机。',
           '不混试玩 App 4622530、支持者 DLC 或主机移植。', 'official_store'),
    source('PARCEL', 'Steam 正式说明 · 包裹、戳章与猫岛', STORE,
           '猫岛邮局有称重、邮资戳章、目的地标签、贴纸、货架和装船流程，可解锁特殊邮票与贴纸。',
           '不写现实邮政流程或额外付费外观。', 'official_store'),
    source('MOON', 'Steam 正式说明 · 月光与邮局旧事', STORE,
           '晚上月光会让部分包裹显示白天没有的线索，可从积压邮包发现邮局的往事。',
           '只用虚构夜间线索，不假定每个包裹都会发光。', 'official_store'),
    source('CATS', 'Steam PC 实玩 · 顾客、标签和特殊包裹', PLAYED,
           '猫岛猫顾客分寄送和取件，取件描述有姓名、重量、样子或痕迹；重物、易碎、冷冻和成对包裹各有看得见的线索。',
           '只问本人看过的游戏道具；不以固定顾客姓名、真实地址或人格判断为依据。', 'firsthand'),
    source('ROUTE', 'Steam PC 实玩 · 船长、Port Windy、Sunny Shores 与 Crescent Bay', PLAYED,
           '船长载来及取走邮件，Port Windy、Sunny Shores 和 Crescent Bay 是本体出现的目的地；路线会变。',
           '保留能认出的英文原地名，以档内船长当次显示的目的地为准。', 'firsthand'),
    source('CAPTAIN', '正式补丁 #8 · 船长目的地调整', announcement('1847920302248993'),
           '更新重新调整了船长驶往目的地的选择。',
           '不承诺固定哪天哪一站，不套早期随机路线的具体逻辑。'),
    source('SOLO', '正式补丁 #7 · 单人可无网络', announcement('1845383656381322'),
           'Windows 正式补丁移除单人模式必须联网的要求；有本体结算界面，修复了船长和钥匙问题。',
           '补丁当时注明 macOS 更新另行安排，离线题只按 Windows。'),
    source('ZOOM', '正式功能更新 · 放大与服务后存档', announcement('1840944183778937'),
           '可放大看包裹、改键，服务顾客后保存。补丁同时发布官方 macOS 版本。',
           '不承诺任意动作都会立即保存。'),
    source('PAIR', '正式补丁 #6 · 成对包裹', announcement('1841579228669285'),
           'Lover parcels 是可成对的包裹，修复了读档后的配对与方向特效。',
           '只在已有一对虚构包裹时使用，不教现实包装。'),
    source('ROOM', '本体补丁 #1 与 #2 · 休息室和冷热仓', announcement('1837955055359010'),
           '补丁确认休息室钥匙、冷热仓纸箱堆、船上存放空间与船长对话。',
           '仅使用已经打开或已经拿到钥匙的具体场景。'),
    source('TAGS', '正式补丁 #3 · 货架标签与主堆清理', announcement('1838407329260084'),
           '正式游戏追加储物标签，新建档在列表上方，清理次要堆有画面反馈。',
           '使用目前可见标签、已取出来的虚拟包裹。'),
    source('CHILD', '正式补丁 #5 · 小猫顾客、退件和修包声', announcement('1841579228661906'),
           '小猫顾客有单独语音，修复包裹和操作储物标签有声音；游戏内有退回包裹。',
           '不假定每轮都有幼猫、相同顾客或相同退件。'),
    source('LABEL', 'Steam PC 实玩 · 游玩中的包裹线索与邮票工具',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=3761442873',
           '可查看虚构姓名、缩写、形状和装饰，也有邮票工具的移除功能。',
           '只讨论虚构猫顾客、可见游戏文字和外观，不搜集真人个人数据。', 'firsthand'),
]


GROUPS = [
    ('柜台来的猫和桌上的活', '具体的取件、寄件和招待顺序。', [
        ('先看取件描述还是先理手边货架', '来取件的猫在柜台说了包裹的样子。你会先照描述去找，还是先把手边几件归回货架？',
         [('先找，想趁还记得这只猫怎么描述', 's'), ('先归位，台边空一点更容易看见要找的东西', 'y')], 'STORE CATS TAGS'),
        ('小猫替家人领包裹', '一只小猫来替家人拿包裹。你会先找名字缩写相同的，还是先找它描述的箱子外形？',
         [('找缩写，先把柜里最可能的几件挑出来', 'navigation_information_review'), ('看外形，想先认出它讲的是哪种盒子', 'r')], 'CHILD LABEL CATS'),
        ('寄件先去称重或先看目的地', '柜台新收到一件要寄出的包裹。你会先把目的地认清，还是先去秤上看这件有多重？',
         [('看目的地，先想好待会放哪一摞', 'y'), ('先称重，趁手上拿着先把这一步做掉', 'f')], 'PARCEL CATS'),
    ]),
    ('称过的包裹想不想再装饰', '用实际邮票模式、贴纸和放大。', [
        ('送出前留一枚特别邮票或直接归架', '这件包裹的邮资和目的地都齐了。你会顺手贴枚喜欢的装饰票，还是放回待发货架？',
         [('贴装饰票，想让这一件有自己的样子', 'creative_edit_trial'), ('先上架，想快点让这一批都能出发', 'f')], 'PARCEL'),
        ('刚解锁邮票是先试贴或留给特别的一件', '拿到了新邮票。你会马上在手边包裹试一下，还是等一件特别合适的再用？',
         [('先试一下，想看看贴上去是什么效果', 'creative_edit_trial'), ('等一件合适的，喜欢把图案留给相衬的盒子', 'a')], 'PARCEL LABEL'),
        ('先在放大屏认贴纸或快做下个', '包裹有个很小的贴纸，你可以放大看。你会先确认这是什么，还是先去整理明显的几件？',
         [('先放大确认，想把这块难辨的地方弄清楚', 'navigation_information_review'), ('先整理其它，想让好处理的那几件先归位', 'pace_flexible')], 'PARCEL ZOOM CATS'),
    ]),
    ('船长今天说去哪儿', '用真实装船、目的地和游戏储物选择。', [
        ('Port Windy 当趟的优先堆', '船长这趟去 Port Windy，也刚卸下一堆新件。你会先找能装船的 Port Windy 件，还是先把新件分好？',
         [('先找 Port Windy，这趟船的东西想先清出来', 'f'), ('先分新件，想摸清今天仓库多了什么', 'y')], 'ROUTE CAPTAIN TAGS'),
        ('Sunny Shores 未到和柜台件', '有一摞 Sunny Shores 包裹，但这次船不去那儿。你会给它们留专架，还是先腾位置给猫岛取件？',
         [('留专架，下次船长叫到时可以直接找一整摞', 'y'), ('先腾给取件，想先照顾眼前会来柜台的猫', 's')], 'ROUTE CAPTAIN CATS'),
        ('Crescent Bay 新目的地还是熟用旧架', 'Crescent Bay 已经解锁，手里也有发往那里的件。你会给它做一组新标签，还是先把它们放到原来放外寄件的架子？',
         [('做新标签，想让新旧不同的去处一眼分开', 'y'), ('放原来的架，先看看新路线会有多少件', 'pace_flexible')], 'ROUTE CAPTAIN TAGS'),
    ]),
    ('特殊件要先安排哪种', '用已存在的成对、冷冻、修复和退件。', [
        ('给成对件找伙伴或先清普通件', '你拿到一个成对包裹，附近还有几件普通件。你会先去找它的另一件，还是先把普通件归好？',
         [('先找另一件，想把这对一起处理', 'f'), ('先归普通件，台面干净以后更容易认出来', 'y')], 'PAIR CATS TAGS'),
        ('冷冻件先进冷仓还是另给其他一摞做标签', '冷仓已经开了，眼前有冷冻件，也有待重新标记的普通件。只够先做一项，你选哪边？',
         [('先放冷冻件，想让特殊件尽快各归位', 'f'), ('先理标签，想让下一趟能看懂这一摞', 'y')], 'ROOM CATS PARCEL'),
        ('退件先确认哪处或先交完眼前一批', '收到了退件，工作台上的下一批也快整理完。你会先查退回来的包裹，还是手上的做完再查？',
         [('先读退件，想看看上一趟哪里弄错', 'r'), ('手里的做完，想留一个清楚的台面再处理它', 'f')], 'CHILD PARCEL LABEL'),
    ]),
    ('天一黑先看发光件或白天留下的活', '只问特殊的月光和邮局里的故事。', [
        ('第一件发光包裹和眼前剩下的货架', '月光下第一次看见包裹发光。你会先看看它多了什么线索，还是把架上最后几件白天的包裹放好？',
         [('先看发光件，想知道晚上和白天有什么不同', 'i'), ('先清架，只差这几件想有始有终', 'f')], 'MOON PARCEL'),
        ('货堆里线索或准备下一轮邮船', '从积压堆里找到了关于旧邮局的线索。你想先接着看这一段，还是先给下次邮船整理外寄件？',
         [('留在旧线索，想知道过去谁把这里变成这样', 'a'), ('先整理外寄，想下次船到能马上继续', 'y')], 'MOON ROUTE TAGS'),
        ('夜间找线索或再走回冷仓', '同一夜，冷仓还有一角没翻过，外面也能看到发光包裹。你先查仓里，还是先看月光下的那件？',
         [('先查冷仓，想把刚开出来的空间认熟', 'y'), ('看月光下那件，好奇暗处的印记长什么样', 'i')], 'MOON ROOM'),
    ]),
    ('货架和新房间要先整理哪头', '具体使用储物标签、钥匙和主堆场景。', [
        ('已有标签怎么分箱', '储物标签到手了，你会先按船的目的地分一排，还是按猫顾客来领的和要寄出的各分一边？',
         [('先设目的地，想把船来以前的东西排清楚', 'y'), ('先分取件和外寄，想让柜台找东西容易一点', 'f')], 'TAGS ROUTE CATS'),
        ('拿到休息室钥匙是否先进去', '拿到了休息室钥匙，门已经能开。你会先进去看一圈，还是清完正在分的那一小摞？',
         [('先看房间，想知道邮局还有什么地方', 'i'), ('分完手边，让这一摞彻底收好再过去', 'f')], 'ROOM TAGS'),
        ('清主堆或先摆标签让后来好找', '主包裹堆还有很多，手边也有空货架。你会先拿一批出来看看，还是先把货架标签贴齐？',
         [('先拿一批，想知道积压里究竟藏了什么', 'i'), ('先贴标签，等箱子冒出来就知道往哪放', 'y')], 'TAGS MOON'),
    ]),
    ('自己一班还是与朋友一起', '使用原生单人及四人内的联机选项。', [
        ('朋友刚进来时是否分工', '和朋友开了邮局。你们会先分出一个人盖章、一个人理仓，还是先各挑看见的活做？',
         [('先分工，想让一箱从柜台到货架都接得上', 'y'), ('各挑手边的，想边做边看看对方喜欢什么', 's')], 'STORE PARCEL'),
        ('一个人续档或约朋友整理旧堆', '你的单人存档还剩一堆旧件。今晚是自己续上一班，还是和朋友开一局一起整理？',
         [('续单人，想按自己刚想好的摆法慢慢做', 'p'), ('一起玩，想看看他们会把仓库摆成什么样', 's')], 'STORE SOLO TAGS'),
        ('同伴在理货架还是先一人看船', '朋友在给架子贴标签，船那边开始准备下一趟。你会过去一起理架，还是先去看船长显示的目的地？',
         [('先理架，想把两个人刚商量的摆法定下来', 's'), ('先看船，回来能告诉队友哪一摞现在有用', 'navigation_information_review')], 'STORE TAGS CAPTAIN ROUTE'),
    ]),
    ('打烊前先做完一件什么', '用真实已服务保存、班后结算和退件。', [
        ('交最后一单后先停还是看结算', '刚服务完一位猫顾客，游戏已经保存。你会在这儿停下，还是继续玩到班后结算出来？',
         [('先停，今天就想慢慢做一点', 'pace_flexible'), ('玩到结算，想把这一班完整做完', 'f')], 'ZOOM SOLO'),
        ('退件留下以后处理或先看看标记', '晚上快停游戏时，看到有一件退回来的包裹。你会先看退件上的标记，还是先把其它箱子放回各架？',
         [('先看退件，记起自己上趟把什么弄错', 'r'), ('先放好其它件，把眼前忙完再看', 'y')], 'CHILD LABEL TAGS'),
        ('班后总结或新一班的灯亮', '班后总结出来了。你更想先看这一班留下的记录，还是关掉总结去看新一班仓库？',
         [('先看总结，想给刚做过的事有个交代', 'management_status_review'), ('看新一班，想早一点知道今天会收到什么', 'i')], 'SOLO TAGS'),
    ]),
    ('什么让你记得那些来柜台的猫', '从可见的顾客语言、邮包和取件回顾。', [
        ('小猫的声音或包裹描述', '来取件的猫里，你更记得小猫的声音，还是有一只把包裹说得像猜谜？',
         [('小猫的声音，听到它就记得那段柜台故事', 'a'), ('像猜谜那只，找到包裹时最有印象', 'f')], 'CHILD CATS LABEL'),
        ('找对盒子或一起分货', '帮顾客找到过一件难认的包裹，也和朋友分过一屋东西。哪种更像你爱玩的部分？',
         [('找对包裹，手上终于有了和描述对得上的那件', 'f'), ('一起分货，几个人忙着做各自一半比较有意思', 's')], 'CATS LABEL STORE'),
        ('名字缩写还是贴纸图案', '回忆一次找件，你先想起来的是标签上那些名字缩写，还是猫描述的某种外观记号？',
         [('名字，喜欢一件件对着小字找到那只猫', 'navigation_information_review'), ('外观记号，遇到特别盒子的样子更忘不掉', 'a')], 'CATS LABEL'),
    ]),
    ('看见仓库从乱到顺的时刻', '从真实库存、标签、贴纸和场景回顾。', [
        ('清主堆后或给货架换标签后', '把主包裹堆清掉一大块、把仓库标签重新贴齐，你做过这两件事。哪件做完更愿意回头看一眼？',
         [('清主堆，原来看不见的地面终于露出来', 'f'), ('贴完标签，看得出来这一间是照我想的摆的', 'y')], 'TAGS MOON'),
        ('看整排分类或只想留一件作品', '你有一排按去处分好的包裹，也有一件贴得很喜欢的盒子。离开邮局前只想记住一项，你留哪个？',
         [('一整排，喜欢包裹都回到安排好的地方', 'y'), ('那一件，看到这张贴纸就会想起自己玩过', 'game_recording')], 'PARCEL TAGS ROUTE'),
        ('休息室或重新理宽的冷仓', '你打开过休息室，也整理过冷仓。回想当时的邮局，哪里的画面更先出来？',
         [('休息室，记得开门前很好奇里面长什么样', 'i'), ('冷仓，记得那里一点点被我理出来', 'y')], 'ROOM TAGS'),
    ]),
    ('船走以后先记起什么', '从本人玩过的航线和特别件回顾。', [
        ('第一次发 Port Windy 与另一站', '你已经把件发过 Port Windy 和 Sunny Shores。哪一次你更记得自己为什么喜欢在码头忙？',
         [('Port Windy，第一次看船按我整理出的那批带走', 'f'), ('Sunny Shores，邮局后来又有新的地方可发', 'i')], 'ROUTE CAPTAIN'),
        ('成对件一起出去或船仓终于整齐', '你送出过一对包裹，也给船理过一趟整齐的货。哪一刻更像你那天玩得最满意的时候？',
         [('成对送出，终于在仓里把这两件认出来', 'f'), ('船上整齐，装完能看出之前分组没有白做', 'y')], 'PAIR ROUTE TAGS'),
        ('航线变化或夜晚光线', '船长换去一处新目的地和邮局入夜冒出发光件，你都玩到过。哪个变化更能勾起回忆？',
         [('新目的地，总想看看下次包裹会移到哪儿', 'i'), ('夜里的发光件，画面让邮局像另一个地方', 'a')], 'CAPTAIN ROUTE MOON'),
    ]),
    ('想再开一班的原因', '从已有的故事线索、合作和班后界面回忆。', [
        ('月光线索或者白天小日常', '你在晚上见过邮局的旧线索，也一个人慢慢理过白天的柜台。哪段最想重温？',
         [('旧线索，想起最开始没弄懂的那段往事', 'a'), ('白天柜台，反复做几个小动作也能玩得舒服', 'pace_flexible')], 'MOON STORE SOLO'),
        ('和朋友摆架或自己看完班后记录', '你跟朋友一起理过仓，也独自做完过一班。哪次的结束更想再感受一遍？',
         [('跟朋友那次，能回看几个人一起理出的地方', 's'), ('自己那次，班后能清楚看到这一班都做了什么', 'management_status_review')], 'STORE SOLO TAGS'),
        ('一直找贴纸或接一单做一单', '你有一晚反复试各种邮票和贴纸，也有一晚一直忙柜台。哪晚更像自己喜欢的玩法？',
         [('试贴纸那晚，能随手做出自己喜欢的样子', 'creative_edit_trial'), ('服务柜台那晚，喜欢一只只猫把包裹领走', 's')], 'PARCEL CATS ZOOM'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CATMAILPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'CATMAIL_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='只回答本人体验过的 Steam Windows 正式本体中的猫岛邮局、虚构道具与人物。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='catmailcopc', title='猫咪邮政', game_ids=['steam-4380490'],
              scope='Steam Windows 正式本体、单人或最多四人合作，覆盖本人已遇见的猫岛顾客、包裹、船长路线、月光和房间。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 官方名《猫咪邮政》与英文 Cat Mail Co.；Windows 原版 2026-07-09 正式发布，独立试玩版和支持者内容另列。',
                               '按公开补丁 #7 与 #8 使用单人离线、船长目的地，未把宣传中的无时限当所有状态都可跳过。',
                               '顾客线索是虚构标签和游戏对白，提问聚焦软件体验和队友配合。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='猫咪邮政 · Steam Windows 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
