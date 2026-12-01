from question_authoring import SIGNALS, pack


PREFIX = 'TSC22825860'
GUIDE = 'https://www.gamespew.com/2026/08/the-sinking-city-2-walkthrough/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Frogwares 续作 Steam Windows 简中页', 'https://store.steampowered.com/app/2825860/The_Sinking_City_2/?l=schinese', 'developer', 'Frogwares 开发发行、2026-08-18、阿卡姆、Windows 标准本体。', 'Steam 标题 The Sinking City 2。'),
    reference('FIRST', 'Frogwares 原版与重制共用入口说明', 'https://support.frogwares.com/kb/faq.php?id=132', 'developer', '750130 启动菜单可选 2019 原篇和 2025 重制，两个都不对应 2825860。', '仅用于版本指认。'),
    reference('BUILD', 'Windows 续作 public 26240055', 'https://steamdb.info/app/2825860/depots/', 'store_build_history', '2026-10-27 Steam 默认构建。', '限定正式 PC 本体。'),
    reference('NEWS', 'Frogwares 1.1.0 和 1.1.1 公告', 'https://steamcommunity.com/app/2825860/allnews/', 'developer', '正式 1.1.1，1.1.0 加纯新开档、继承库存、加两件衣装、改提示。', '题面不采 Holloway Manor 豪华版独占。'),
    reference('HELP', 'Frogwares 基础调查与安全屋 FAQ', 'https://steamcommunity.com/app/2825860/discussions/0/589561020200166777/?ctp=2', 'developer', '同组线索、梦境精华、天赋台、储物、E.R.C. 启动笔和地图任务。', '只取虚构谜题界面及游戏内选择。'),
    reference('BRAIN', 'Frogwares 调查难度与背景档案 FAQ', 'https://steamcommunity.com/app/2825860/discussions/0/588435738025143848/', 'developer', 'Brainy 不高亮调查关键字，背景资料高亮不变。', '游戏选项，不写现实调查法。'),
    reference('CN', '简中 PC 正式版剧情实机', 'https://www.bilibili.com/video/BV1pibX68EcV/', 'firsthand_gameplay', '中文用名《沉没之城2》，阿卡姆水闸、图书馆、教堂、旅馆、医院及鱼市。', '取正式商品的正篇点位。'),
    reference('INTRO', 'PC 实测公寓、水闸和图书馆路', 'https://www.gamesrecon.com/the-sinking-city-2-part-1-walkthrough-reach-the-library-annex', 'firsthand_gameplay', '卡尔文与菲伊、公寓资料、船、图书馆别馆、水闸调查和第一个安全屋。', '不使用谜面固定答案或现实手段。'),
    reference('LIB', '本体前半一手通关和调查组', GUIDE, 'firsthand_gameplay', '图书馆附馆地图及书架、教堂记录与方尖碑、印刷版拼图。', '标准游玩，位置与 PC 实机交叉。'),
    reference('HOTEL', 'Windows 旅馆段实录', 'https://www.youtube.com/watch?v=nt2K0ImdrGw', 'firsthand_gameplay', 'Devil’s Reef、Lorelei、员工资料、账本、钥匙和独立谜面。', '实录作者视频分段号不是游戏章节号。'),
    reference('HOSP', '医院棱镜、无线电及面具实测', GUIDE, 'firsthand_gameplay', 'Akeley 医院地图、棱镜颜色台、回忆及无线电线索。', '游戏内装置，不使用现实操作。'),
    reference('FISH', 'Windows 鱼市与记忆实录', 'https://www.youtube.com/watch?v=Jvl1Qa2GvYI', 'firsthand_gameplay', 'Leyden 罐、鱼市标本与雕像、记忆段落。', '游戏内单人体验，脚本不提供谜底。'),
    reference('LATE', '本体鱼市至最后区域一手通关', GUIDE, 'firsthand_gameplay', '鱼市说明书、Ezekiel、Old Freddie 线索、Cold Comfort 画廊和安全屋。', '取相同 PC 正篇。'),
    reference('COLL', '续作图鉴、地图、随身物品的实机记录', 'https://www.youtube.com/watch?v=eTPxFdIqsMU', 'firsthand_gameplay', '旧文书、无线电、梦境精华、扩容及线索枚举。', '只用本体可发现项目。'),
    reference('PC', 'Windows 11 实测人物与二周目', 'https://www.pcgamer.com/games/horror/the-sinking-city-2-review/', 'firsthand_gameplay', '菲伊与卡尔文、城市背景、阿卡姆分章、Ex Oblivione。', '继承细项按正式 1.1.0 更新。'),
    reference('FLASH', 'PC 实测图书馆回忆', 'https://www.tomsguide.com/gaming/pc-gaming/the-sinking-city-2-is-one-of-my-biggest-gaming-surprises-of-the-year-and-its-scratching-that-resident-evil-itch', 'firsthand_gameplay', '第一幕床边、图书馆里两人的过去、音乐和淹没都市氛围。', '只按这一个游戏。'),
]


SLOTS = [
    ('上船前后先做什么', '用实际城市、地图与公寓作第一组选项。', [
        ('卡尔文刚离开床边，公寓还有几份能看的资料。你先看看屋里，还是直接下楼去找船？', 'INTRO FLASH CN',
         [('先看资料，想弄清他和菲伊原本在这里做什么', 's'), ('先下楼，想看看洪水把外面变成了什么样', 'w')]),
        ('第一道水闸挡住了船。靠岸后，你先找一眼安全屋，还是往能看到水闸的地方去？', 'INTRO HELP CN',
         [('先认安全屋，来回跑时至少知道能在哪停一下', 'q'), ('先看水闸，想弄明白这一路为什么过不去', 'p')]),
        ('进了米斯卡托尼克图书馆附馆，附近可以找地图，也能先往楼上走。你会先做哪件？', 'LIB INTRO COLL',
         [('先找地图，好知道各层有哪几个房间', 'q'), ('先上楼，喜欢先看一眼附馆里面实际长什么样', 'w')]),
    ]),
    ('读到的两条线索怎么用', '三个不同章节的实际证据组。', [
        ('拿到水闸接线笔记和开关记录后，你会先在调查页连起来，还是先回水闸看现场？', 'INTRO HELP LIB',
         [('先在调查页连，想弄清两条记录怎么对得上', 'p'), ('去水闸看看，到装置边比较容易想明白', 'i')]),
        ('教堂里找到写钟声的报告和老资料。你会先读完它们，还是先去教堂旁的水闸？', 'LIB CN HELP',
         [('把资料读完，想知道那口钟早先发生过什么', 's'), ('先去水闸，想看看报告说的是哪处', 'i')]),
        ('鱼市找到几份莱顿瓶的说明。你会先把文书在调查页接到一组，还是先去看自己还差几个瓶子？', 'FISH LATE HELP',
         [('先连文书，比起到处走我想先弄清瓶子的用途', 'p'), ('先找瓶子，手边东西凑全之后再看文字', 'c')]),
    ]),
    ('往里走前要不要多绕一趟', '图书馆、钟楼附近、鱼市实际探索时的不同动机。', [
        ('附馆楼上的书架能移动，绕一段之前也还有房间没看。你先动书架，还是先把这一层逛完？', 'LIB COLL CN',
         [('先动书架，想看看转完之后哪段路会打开', 'i'), ('逛完再动，免得一会儿漏掉还能取的档案', 'c')]),
        ('到了救赎教堂，方尖碑那边还有一条可选调查。你先花时间看它，还是先往下一段推进？', 'LIB CN HELP',
         [('先看方尖碑，想知道这些符号到底和教堂有什么关系', 'p'), ('先走下一段，更想接着看卡尔文找人的事', 's')]),
        ('阿卡姆鱼市已经能绕到一片没逛过的区域，当前目标也在地图上。你先清一圈附近的线索，还是按目标走？', 'FISH LATE HELP',
         [('清一圈，第一次来就想看看鱼市都留下了什么', 'w'), ('按目标走，我来这里最想弄清菲伊接下来怎样', 's')]),
    ]),
    ('回到安全屋先用什么', '队列和天赋均按本体实际菜单。', [
        ('安全屋已经有天赋台，手边的梦境精华够换一项。你现在换一个会用的天赋，还是先留到发现另一项？', 'HELP NEWS COLL',
         [('现在换，拿到了点数就想亲手试一下', 'g'), ('先留着，想看全选项再按常玩的方式配', 'b')]),
        ('安全屋能存东西。现在包快满了，你想回去整理再进医院，还是只捡眼下要用的东西？', 'HELP HOSP COLL',
         [('先整理，进到医院里不用为每件东西再让位置', 'y'), ('先往里走，那些暂时用不到的东西可以下趟来拿', 'q')]),
        ('手上有一支 E.R.C. 启动笔。你会打开面前的储物箱，还是先留给后面还没探索的箱子？', 'HELP COLL HOSP',
         [('先开眼前这个，当前能用的资源比较实在', 'f'), ('留给后面，好奇另一个区的箱里会有什么', 'w')]),
    ]),
    ('旅馆资料先看哪一份', '资料、地点和角色是 Devil’s Reef 段确有的内容。', [
        ('到了魔鬼礁旅馆，找洛蕾莱和查看旅馆账本都还来得及。你先对房间和人名，还是直接去地图上的目标？', 'HOTEL LIB COLL',
         [('先看账本，想弄清她和哪间客房有关', 'p'), ('直接去目标处，找到她比把记录看齐更着急', 's')]),
        ('旅馆里找到一张歌词纸和一封信。你会停下来看看两者有没有关系，还是把它们留在调查页继续找人？', 'HOTEL LIB HELP',
         [('停下来对，歌曲塞进线索里让我想弄懂用意', 'p'), ('继续找人，等眼前这件事有了着落再翻纸', 's')]),
        ('看到旅馆里一组和洛蕾莱有关的箱子后，你会先把同组条目点出来，还是多逛一个楼层再打开调查页？', 'HOTEL LIB COLL',
         [('先点条目，先弄清已经找到的东西之间有什么关系', 'p'), ('再上一层，能不能找到额外一件更让我在意', 'w')]),
    ]),
    ('医院的机关怎么想', '让虚构棱镜、无线电和面具各担一个真实备选。', [
        ('在 Akeley 医院，棱镜要去三处装置充能。你会先把各处的位置在地图上看一遍，还是到第一台边上就开始试？', 'HOSP CN HELP',
         [('先认位置，免得拿着棱镜在几个房间之间反复绕', 'q'), ('先试一台，等看见反应再研究其余两处', 'i')]),
        ('医院无线电谜题旁收到了几份证词。你想在调查页先理清哪份是谁的，还是先看无线电屏幕上到底要填什么？', 'HOSP HELP NEWS',
         [('先理证词，从人物和各自说的话入手', 'p'), ('先查屏幕，得知道要找哪一种信息再回头读', 'i')]),
        ('拿到医院里一枚人脸面具后，地图上还有几扇门没查看。你会先找这枚面具对应的门，还是先把新房间扫一遍？', 'HOSP CN COLL',
         [('先找对应的门，想趁现在能对上号就去确认', 'p'), ('先看新房间，沿路也可能遇到想读的资料', 'w')]),
    ]),
    ('怎么玩调查提示和存档', '只用已发布的难度、图鉴和二周目选项。', [
        ('开局的调查难度可以选高亮线索，也可以选 Brainy 自己读。你更想用哪种方式查阿卡姆的文书？', 'BRAIN HELP PC',
         [('用高亮，想把阅读时间留给册子讲的故事', 's'), ('选 Brainy，哪句话有用我想自己挑出来', 'p')]),
        ('通关后能开纯新档，也能进 Ex Oblivione 延续扩过的物品栏。第二次你会选哪个？', 'NEWS PC COLL',
         [('纯新档，想重走一次从什么也没有开始的过程', 't'), ('用 Ex Oblivione，想把之前花时间取得的升级用下去', 'g')]),
        ('刚在安全屋停下来，地图上还有个没去的地方，图鉴里也有新文书。你先翻一遍图鉴，还是留到下一次休整？', 'HELP COLL LIB',
         [('现在翻，好奇刚才拿到的纸里提到的都是谁', 's'), ('出发去新地点，到了那里再把资料一起读', 'w')]),
    ]),
    ('离开街区前还想查什么', '用街区额外线索、档案与新衣装区分选择。', [
        ('鱼市里有一组 Ezekiel 的私人文字，找瓶子的主线也能接着推进。你先翻文字，还是继续找东西？', 'LATE FISH HELP',
         [('先看信，已经翻到一半，想知道这两个人发生过什么', 's'), ('先找瓶子，主线进了鱼市之后我想一次接下去', 'q')]),
        ('到最后区域的画廊后，地图上仍有放着梦境精华的旧箱。你先回去补这一份，还是往新房间走？', 'LATE COLL HELP',
         [('回头补，天赋页还有一项我想攒出来', 'g'), ('走新房间，已经来到这儿更想看后面的事', 'w')]),
        ('在衣柜里发现一套新衣服。你会先预览换装，还是用原本那身进下一章？', 'NEWS PC',
         [('先预览，想看看衣服和阿卡姆的画面搭不搭', 'a'), ('沿用原本的，已经习惯卡尔文在故事里的样子', 'r')]),
    ]),
    ('哪段人物回忆更清楚', '回顾卡尔文和菲伊的不同具体经历。', [
        ('开头卡尔文守在床边，后来又看见图书馆里两个人的过去。你更记得他此刻的样子，还是过去那场相遇？', 'FLASH INTRO PC',
         [('床边，他为什么决定留下来，在这里就看出来了', 's'), ('图书馆，那个场景更能看出两个人平时怎么相处', 'o')]),
        ('旅馆和图书馆之间来回那段，你更记得洛蕾莱的故事，还是卡尔文再回去找科朗坦时的急切？', 'HOTEL LIB COLL',
         [('洛蕾莱，翻过那么多旧物才慢慢认识她', 's'), ('再见科朗坦时，想知道这两个人下一步如何办', 'o')]),
        ('医院折返几次后，你更惦记卡尔文终于接到有关菲伊的线索，还是各个科室留下的旧记录？', 'HOSP FLASH PC',
         [('有关菲伊的线索，我进医院一直在挂念她', 's'), ('科室旧记录，每份放在一起更能看出医院以前什么样', 'p')]),
    ]),
    ('哪种拼线索最想再体验', '回顾互不相同的谜题和档案。', [
        ('那段印刷机谜题，你更记得几块印版放齐的画面，还是先把印版和写在纸上的标记对起来的过程？', 'LIB NEWS CN',
         [('印版放齐那下，眼前终于出现完整的东西', 'f'), ('先对标记，中间想通的几个小地方更有意思', 'p')]),
        ('解过医院无线电后，你最记得几份证词的内容，还是装置最后终于有反馈的那一刻？', 'HOSP NEWS HELP',
         [('证词，人物的声音让这一间屋的故事变清楚了', 's'), ('最后机器有了反应，前面试了几次终于连起来', 'f')]),
        ('在鱼市读过 Old Freddie 的几份资料后，你更记得那个人的故事，还是查到几条记录可以一起读的那下？', 'LATE FISH HELP',
         [('这个人，鱼市从那时起就有了曾经住在这里的人', 's'), ('可以一起读，喜欢原来分散的页终于能对应上', 'p')]),
    ]),
    ('水淹的阿卡姆留了什么印象', '回顾船、实地地点和地图拓展。', [
        ('第一次坐船进阿卡姆，你更记得水上看到的楼房，还是地图出现新地点后自己绕过去的那段路？', 'INTRO PC CN',
         [('是楼房，整条街都没在水里那一眼很好记', 'a'), ('是那段路，知道前面还能去新地方时最想继续玩', 'w')]),
        ('走过救赎教堂后，你更记得外面那座方尖碑的样子，还是旧文书记下钟声的用处？', 'LIB CN COLL',
         [('方尖碑，一走出门就被它的样子吸引', 'a'), ('旧文书，读完才觉得教堂里面过去有人生活过', 's')]),
        ('后来再看地图，你更记得 Akeley 医院几层之间慢慢摸熟的路，还是鱼市一个个以前没去过的区域？', 'HOSP FISH HELP',
         [('医院的路，绕过几回后自己就知道下一扇门在哪', 'p'), ('鱼市的区域，每次开图都会多看到不一样的角落', 'w')]),
    ]),
    ('通关回想自己记下了什么', '用次回合、收藏和安全屋的不同体验结束。', [
        ('如果再开一档，你更想对照两周目相同的调查线索，还是去翻第一次错过的图鉴和无线电记录？', 'NEWS COLL HELP',
         [('对照旧线索，知道结局后看同一页可能会有不同想法', 'p'), ('找漏掉的记录，想把以前一闪而过的内容补上', 'c')]),
        ('用过安全屋天赋台之后，你更记得梦境精华终于攒够，还是把一路有兴趣的几项实际装成一套？', 'HELP NEWS COLL',
         [('终于够点，拼过的那些线索总算有回报', 'f'), ('装成一套，手边的东西到这一步才开始好用', 'b')]),
        ('收尾回看档案，你最想重看卡尔文和菲伊有关的部分，还是沿着章节翻一翻阿卡姆的地图变化？', 'PC FLASH COLL',
         [('重看两个人，最放不下的始终是他们的事', 's'), ('翻地图，想看看自己走过的阿卡姆从哪儿连到哪儿', 'w')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        key = 'primary' if index == 0 else f'alt-{index}'
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 2026 Steam Windows《沉没之城2》标准版作答，使用阿卡姆、卡尔文和菲伊的故事。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.the-sinking-city-2', '沉没之城2', ['steam-2825860'],
    'Frogwares 2026 Steam Windows 独立续作本体 1.1.1（public 26240055）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('此 Steam ID 为 The Sinking City 2。2019 原篇和 2025 重制在 750130，完全独立。',
           '以阿卡姆续作本体的场景、谜面、玩家自定调查、储物与迭代为背景，无原篇奥克蒙特案件。',
           '付费 Holloway Manor 不作为适用条件。扩容与纯新档按已上线的 1.1.0 更新核对。'),
)]
