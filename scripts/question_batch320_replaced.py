"""REPLACED, Sad Cat Studios' full Windows release."""

from question_authoring import pack, source, three_situations

SOURCES = [
    source('RPLC_PC', 'Steam 正式 PC 商品', 'https://store.steampowered.com/app/1663850/?l=schinese',
           'official_product', '完整 Windows 本体、中文、萨德猫工作室、80 年代像素构图与 R.E.A.C.H.'),
    source('RPLC_LOG', '开发者 Steam 5 月功能更新', 'https://steamcommunity.com/app/1663850/allnews/',
           'developer_patch_notes', '章节选择显示收集进度、可关画面黑边、对话快转'),
    source('RPLC_PLAY', 'Windows 本体全章与道具实录', 'https://www.youtube.com/watch?v=r1keCmLwfo4',
           'firsthand_gameplay_video', '时间轴列出站里街机、漫画、磁带和扫描记录；18 分起第一章'),
    source('RPLC_STORY', '正式版 Steam 全剧情实录', 'https://www.youtube.com/watch?v=03IP4_yNpjM',
           'firsthand_gameplay_video', '实验室、旧车站、Tempest 与 Veronica 的情节、终章与片尾'),
    source('RPLC_STATION', '实机路线和可选任务逐章记录',
           'https://gamersocialclub.ca/2026/04/14/replaced-collectibles-upgrades-and-side-quests-guide/',
           'firsthand_gameplay', '第 1、2、4、5、7、8 章磁带和扫描名，医院、工坊、街机房、地图、漫画'),
    source('RPLC_FOUR', '第四章车站的实机记录',
           'https://intoindiegames.com/walkthroughs/replaced-complete-walkthrough-chapter-4/',
           'firsthand_gameplay', 'Edward 委托、地图片段、Susan 街机 Jumper、磁带摊、David 和医院'),
    source('RPLC_SEVEN', '第七章漫画收集实录', 'https://www.youtube.com/watch?v=Bv7XuBlEVlI',
           'firsthand_gameplay_video', '旧车站第七章来信、返回医院、漫画六本、No Tomorrow 和第三台街机'),
    source('RPLC_SEVENTEXT', '第七章车站与回忆记录',
           'https://intoindiegames.com/walkthroughs/replaced-complete-walkthrough-chapter-7/',
           'firsthand_gameplay', '被救女子、R.E.A.C.H. 的回忆、与 Veronica 说话、探访议事处和街机房'),
    source('RPLC_GAME', 'Sad Cat Studios 在 Xbox Wire 介绍游戏角色',
           'https://news.xbox.com/en-us/2026/04/14/replaced-combat/',
           'developer', '失去原形的 R.E.A.C.H.、车站工程师 Yo-Yo、人工智能与人类躯壳带来的叙事'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'

SCENES = [
    ('路上先留意什么', '比较追线索、收集声音或观察地点。', (
        ('逃出实验室后，走廊里能捡《Lab Rat》。你会停下收这首曲子，还是先赶到外面看看？',
         '停下来收，想听听外面的音乐和实验室比有什么不同|先到外面，这段一结束就想知道人到底去了哪', 'c s', 'RPLC_PLAY RPLC_STATION'),
        ('第一章碰到《幸存者回忆录》的扫描提示。看见前面还有路，你会怎么做？',
         '停下读，想知道我来之前这里经历了什么|继续走，想直接去下一处看看活着的人怎么过', 'p w', 'RPLC_PLAY RPLC_STATION'),
        ('西站里一边是市场的磁带摊，另一头是 Susan 的小街机房。你第一回先逛哪？',
         '先去摊位，想从他们留着的音乐认识这个地方|先去街机房，想看看还在那儿待着的人', 'a o', 'RPLC_STATION RPLC_PLAY'),
    )),
    ('车站里帮谁办件事', '比较关系、资源与可选任务。', (
        ('第二章到了西站，医生在等零件，Susan 也想修街机。两件都能接，你先去找谁？',
         '先去医生那里，想帮这群人维持住医院|先找 Susan，想看看那间街机房修好后会是什么样', 'o y', 'RPLC_STATION RPLC_PLAY'),
        ('第四章看到 Edward 打听 Tempest 的地图，Susan 又开了 Jumper。离开前先留时间给哪个？',
         '先听 Edward 说完，想明白他为什么非要这张地图|先玩一轮 Jumper，想试试新机台比上回那台难多少', 's t', 'RPLC_FOUR RPLC_PLAY'),
        ('第七章回西站，刚看到 Tempest 找漫画的纸条，也可以去和 Veronica 说话。你会先去哪个？',
         '把漫画的事先记起来，想趁离开前跑完几处地方|先找 Veronica，回来最想知道她过得怎么样', 'q o', 'RPLC_SEVEN RPLC_SEVENTEXT'),
    )),
    ('在街机上再留一局', '比较守着街机、换玩法或继续叙事。', (
        ('Susan 的第一台街机修好了。你会多开几局试分数，还是先把 David 托你的事接上？',
         '多开几局，想看这台机器玩熟以后能到多少分|先去办 David 的事，想看站里几个人串在一起怎么过', 'k o', 'RPLC_STATION RPLC_PLAY'),
        ('Jumper 差一点就过了 Susan 的分数，你刚好知道 Edward 在楼梯旁等人。你先去哪里？',
         '再来一局，上一回怎么丢的分我还记得|先去楼梯，那阵更想把 Edward 的事听完', 'f s', 'RPLC_FOUR RPLC_PLAY'),
        ('第七章的街机已经玩过一轮，Tempest 的漫画还缺一本。现在只够做一件事，你做哪个？',
         '再玩一轮，刚才手上有感觉，想把分数再往上抬|找漫画，已经找到了这么多，想亲手凑成一套', 't c', 'RPLC_SEVEN'),
    )),
    ('在扫描件前停多久', '比较看懂世界、保存线索或沿主线走。', (
        ('扫描到凤凰公司创立的记录后，你会停下把它读完，还是在西站多听几个人怎么说？',
         '读完记录，把这家公司那么早在做的事理一遍|去听站里的人，想知道公司做的事落到他们身上是什么样', 'p r', 'RPLC_STATION'),
        ('第四章回诊所时，布景后面闪了一下扫描提示。你会回头试着找出来，还是先跟到这一章后面的剧情？',
         '回去找，刚才没看到它到底在什么东西上|先过剧情，重新见到站里的人以后迫不及待想知道下一步', 'w s', 'RPLC_FOUR RPLC_STATION'),
        ('第七章还能扫描演出海报和朋友的便条。留着这段时间，你更想把哪一样的细节看够？',
         '看演出海报，想想他们以前怎么在站里办起演出|读朋友的便条，想知道这两个人怎么说起彼此', 'a o', 'RPLC_SEVEN RPLC_SEVENTEXT'),
    )),
    ('看一眼可以自己调整的体验', '比较电影构图、操作反馈与交流节奏。', (
        ('刚进凤凰城时可以关掉上下黑边。你倾向于留下原来的宽银幕比例，还是把画面撑满？',
         '留下宽银幕，想保留城里那些横长镜头的感觉|铺满画面，跑跳时我更喜欢眼前每块地方都容易看清', 'a t', 'RPLC_LOG RPLC_PC'),
        ('更新后重读看过的车站对话。如果是为了补第四章的事，你还会等人物说完吗？',
         '会，重新回来可能会听出他说这句话时不一样的地方|看懂后就翻下去，想把这次回来要办的事办完', 'r q', 'RPLC_LOG RPLC_FOUR'),
        ('游戏更新后能挑章回放。西站画面太暗时，你想先调显示再看一遍，还是按现在的画面把人找齐？',
         '先调一下，知道原先那些颜色在屏幕上怎样才看得舒服|先按熟悉的画面玩，这回来是想见站里的人', 'a o', 'RPLC_LOG RPLC_PLAY'),
    )),
    ('离开西站前再检查一处', '比较安排剩余时间、自选目标与照料角色。', (
        ('刚把 Susan 的事办好，医院那边的事还没交。你会先回医院跑完这件事，还是在街机房留一会儿？',
         '先回医院，怕下次接着玩时忘了这件|在街机房留一会儿，难得回来能安稳玩一会儿', 'y h', 'RPLC_STATION RPLC_PLAY'),
        ('Tempest 的漫画已经找了几本。到了工坊附近，你想先进去找齐漫画，还是停下来和 Yo-Yo 说几句？',
         '先把漫画找齐，知道这处也有线索就想亲手翻到|先找 Yo-Yo，喜欢看车站里这个人平时都在忙什么', 'c r', 'RPLC_SEVEN RPLC_SEVENTEXT RPLC_GAME'),
        ('在第四章接了 Edward 的事，又看见磁带摊。离开这一带以前，你想哪件先做完？',
         '先查地图，想知道 Edward 为什么觉得那上面有出路|先去捡摊位的磁带，离开西站前想把这首歌带上', 's c', 'RPLC_FOUR RPLC_PLAY'),
    )),
    ('在路上选哪种空隙', '比较查室内细节、动手解机关与仔细看环境。', (
        ('第三章给发电机找电池时，房间后面还有扫描提示。你先看发电机通了会开去哪里，还是留一步去读那条记录？',
         '先让它转起来，想看看这个区块怎么通往后面|先多走一步扫记录，想知道这台机器所在的地方出过什么事', 'y p', 'RPLC_STATION RPLC_PLAY'),
        ('去中央核心时，牌子边上能扫描一封烧过的信。你会留下把信看一下，还是先从那扇门进去？',
         '停下看信，想看一个留在里面的人到底想说什么|进门，走了这么久更想亲自看里头的样子', 'r w', 'RPLC_STATION RPLC_STORY'),
        ('从相对安静的车站向凤凰城深处走，你会在大景刚出现时停一停，还是先把这一段平台走顺？',
         '停一停，想看像素画里远处和近处是怎么层在一起的|先把平台走顺，观察一下连续几个落脚点的节奏', 'a t', 'RPLC_PLAY RPLC_PC'),
    )),
    ('在章节里决定补哪一件', '比较补档案、重看人物和追求完成。', (
        ('章节选择显示西站收集还没齐。你先重开第四章补那段地图支线，还是去第七章找剩下的漫画？',
         '第四章，想把 Edward 没听完的事补上|第七章，喜欢看到一套漫画从散着到凑齐', 's c', 'RPLC_LOG RPLC_FOUR RPLC_SEVEN'),
        ('想再留一晚给游戏，你会用选章回到最早的实验室看事故，还是回西站看同伴相处？',
         '回实验室，想对一下当时没听懂的几句话|回西站，喜欢那里的人会在旧地方做自己的事', 'p o', 'RPLC_LOG RPLC_STORY RPLC_SEVENTEXT'),
        ('重玩时，第一章的音乐已经齐了，早期扫描还有空缺。你会补这一章的空缺，还是直接重看最后离站的部分？',
         '补扫描，把开始那一段还缺的条目找回来|重看离站，最想重新体验那几个人分别时的感觉', 'c r', 'RPLC_LOG RPLC_STATION RPLC_STORY'),
    )),
    ('故事先想到谁', '回顾叙事里角色关系、人的身体和城市本身。', (
        ('想起 R.E.A.C.H. 第一次发现自己在 Warren 身体里，你更好奇身体怎么一回事，还是他后来怎么跟人相处？',
         '先想事故，知道怎么发生的以后才想得通他为什么这么决定|先想后来，想看他对那些人的理解是从哪开始变的', 'p r', 'RPLC_PC RPLC_STORY RPLC_GAME'),
        ('Tempest 的漫画和留在医院的人都很难忘。你更想重听哪一段？',
         '漫画这条，一件很小的爱好就能看出 Tempest 是什么样的人|医院那里，想再看看站里的人怎样一个个帮上忙', 'r o', 'RPLC_SEVEN RPLC_SEVENTEXT'),
        ('到最后回想凤凰公司，哪种讲法给你印象更深？',
         '开头实验室的人和屏幕，几句对话里已经埋了后面的事|靠一路找到的扫描记录，像自己拼出公司的过去', 's p', 'RPLC_STORY RPLC_STATION'),
    )),
    ('最记得的声音和画面', '回顾审美、熟悉感和发现。', (
        ('你脑子里先出现哪个 REPLACED 画面，凤凰城外头的霓虹，还是西站那排小摊？',
         '凤凰城，远景和人物的反差一下就认得出来|西站的摊位，反复从这走过以后每家铺子都挺亲切', 'a h', 'RPLC_PC RPLC_PLAY'),
        ('听到《No Tomorrow》时，吸引你的是这首歌，还是你在 Tempest 的地方找到它这件事？',
         '是音乐本身，曲子一出来就想多听一会儿|是找它时的地方，后来听见也会想到我当时在那里翻东西', 'a w', 'RPLC_SEVEN'),
        ('再看到旧车站，你更会盯着招牌和画面景深，还是去认那些曾经说过话的人？',
         '看招牌，像素画里那些小店名隔很久还记得|认那些人，回到同一个地方对我来说是重新见人', 'a o', 'RPLC_PLAY RPLC_SEVENTEXT'),
    )),
    ('什么样的旧物想留下', '回顾收集的动机、追求完成或重访片段。', (
        ('走完所有章，游戏里的磁带和 Tempest 的漫画只选一样留个纪念，你选哪套？',
         '留磁带，想起一段路时通常先想起它配的音乐|留漫画，六本凑在一起会让我记得那次怎么翻遍西站', 'a c', 'RPLC_PLAY RPLC_SEVEN'),
        ('西站三次回来，最后哪种小事让你最有成就感？',
         'Susan 的分数终于被我超过了，几次玩下来能感觉手变熟|医院和街机房的人有了后续，我记得自己帮过谁', 't o', 'RPLC_PLAY RPLC_FOUR RPLC_SEVEN'),
        ('补第七章时，你最想在最后看到什么？',
         '缺的扫描都补齐了，终于能把这个地方的一点前后情形讲明白|Veronica 和 Tempest 的小故事又接上了，补齐多少并不着急', 'c r', 'RPLC_LOG RPLC_SEVEN RPLC_SEVENTEXT'),
    )),
    ('留给下一次的地方', '回顾主动复玩、沉浸与读懂另一层。', (
        ('如果朋友只能想象你玩过的一段，你会描述凤凰城的远景，还是讲 Susan 在旧站修街机的事？',
         '描述远景，我想让他先看到这座城长什么样|讲 Susan，想让他知道这个地方其实有具体的人在过日子', 'a o', 'RPLC_PC RPLC_STATION'),
        ('片尾结束时，你更愿意再选一章找漏掉的记录，还是从头走一遍感受 R.E.A.C.H. 的变化？',
         '选一章找记录，想把某处终于补完整|从头走一遍，知道结局以后想看早期他怎么想事情', 'q r', 'RPLC_LOG RPLC_STORY'),
        ('如果以后只回一处，你想再看凤凰城第一次铺满屏幕，还是再到西站街机旁坐一会儿？',
         '回凤凰城，想重温第一次看见那片大景时的惊讶|回街机房，后来重玩更想待在轻松一点的地方', 'w h', 'RPLC_PLAY RPLC_STATION'),
    )),
]

PACKS = [
    pack('replacedpc', 'REPLACED（科幻及赛博朋克）', ['steam-1663850'],
         'Sad Cat Studios 正式 Windows 本体，按玩过的西站、扫描、街机、剧情和已开放的章节选择作答。',
         [three_situations(number, title, purpose, *scenarios)
          for number, (title, purpose, scenarios) in enumerate(SCENES, 1)],
         notes=('独立对应 2026 正式 PC 作品，章节选择与黑边选项按后续补丁。'
                '简体中文 Steam 商品保留 REPLACED 原名。',)),
]
