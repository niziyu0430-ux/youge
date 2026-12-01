"""Blacksad: Under the Skin, Steam Windows base game (1003890)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('BS289_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 正式版《黑猫侦探：深入本质》',
            'https://store.steampowered.com/app/1003890/Blacksad_Under_the_Skin/?l=schinese',
            'official_product', '约翰·墨萨德、乔·邓恩、索尼娅的官方简中名|1950 年代纽约|对白、推理与结局',
            '只使用 1003890 本体的虚构事件。'),
    _source('PUB', 'Microids 本体发布说明与笔记本机制', 'https://www.microids.com/blacksad-is-starting-his-investigation-today/',
            'official_product', '多选对白影响角色关系|调查笔记|错误组合后保留已收线索|猫的感官',
            '只用阅读、收集和日常观察。'),
    _source('GUIDE', 'Microids 正式版故事阶段与场景指南',
            'https://support.microids.com/en/support/solutions/articles/23000020587-blacksad-under-the-skin-walkthrough',
            'developer_walkthrough', '索尼娅、餐馆、玛丽和球馆资料|各阶段的人物和场景',
            '候选题的道具仅用普通物品，省去与现实违法或伤害相关的细节。'),
    _source('CARDS', 'Microids：体育明星卡的场景与随机槽位说明',
            'https://www.microids.com/blacksad-under-the-skin-collection-cards-guide/',
            'developer_walkthrough', '俱乐部、耶鲁的公寓等有体育卡|一本收集册分运动|每个场景的卡出现在多个随机位置',
            '题干说卡片可见时才看，不承诺固定槽位。'),
    _source('EARLY', '原生对话记录：接受委托、俱乐部、餐馆和唐娜', 'https://www.neoseeker.com/blacksad-under-the-skin/Taking_the_Case',
            'firsthand_gameplay_reference', '索尼娅的来访与报酬|答应协助采访|斯米尔诺夫与唐娜的通话|玛丽说起餐点和工作',
            '基于实际可选对白进行中文短写，保留前置条件。'),
    _source('JAKE', 'Gameswelt PC 版实玩：杰克在拳馆的几组话题',
            'https://www.gameswelt.de/blacksad-under-the-skin/komplettloesung/komplettloesung-mit-fundorte-aller-sticker-299924/3',
            'firsthand_gameplay_reference', '乔的萨克斯经历、索尼娅与鲍比的家庭和拳击生涯均可问',
            '只用拳馆里的平常交流。'),
    _source('COACH', 'Gameswelt PC 版实玩：索尼娅请杰克做教练',
            'https://www.gameswelt.de/blacksad-under-the-skin/komplettloesung/komplettloesung-mit-fundorte-aller-sticker-299924/9',
            'firsthand_gameplay_reference', '杰克带练和索尼娅的聘用对话', '仅核对拳馆的训练背景和人物去向。'),
    _source('MEMORY', 'PC 实玩：玛丽的客厅和耶鲁公寓里的相片与书',
            'https://vgtimes.ru/guides/62230-prohozhdenie-blacksad-under-the-skin-vse-vazhnye-resheniya-i-kollekcionnye-predmety.html',
            'firsthand_gameplay_reference', '围巾和相片|体育卡与书|客厅里的樱桃派、电视和照片|办公室里关于娜塔莉娅的选择',
            '只使用可见的装饰、食品、人物对话和相片。'),
    _source('PROGRESS', '原生画面回看：漫画页进度、存档点与体育卡册',
            'https://trophyunlocked.blogspot.com/2021/07/blacksad-under-skin.html',
            'firsthand_gameplay_reference', '进度页可回已开放段落并继续推进|暂停菜单里的名人堂卡册|卡背介绍',
            '回看选择仅在已读存档点内，避免承诺随意重读整段。'),
    _source('TRAITS', '实玩研究：角色性格栏和选项反馈', 'https://dialnet.unirioja.es/descarga/articulo/8084747.pdf',
            'primary_gameplay_research', 'My Blacksad 记录其性格变化|诚实、实用与人际倾向|漫画式表现',
            '玩家按游戏界面中已记录的选择作答。'),
    _source('ACH', 'Microids 本体成就与多结局', 'https://www.microids.com/blacksad-under-the-skin-achievements-and-trophies-en/',
            'official_achievement_list', '读书活动|不同结束场景|帮助街边人物|体育卡',
            '用于核实普通支线与结局回看。'),
    _source('ART', 'Microids 游戏官网：设定、爵士与全新原作故事', 'https://www.microids.com/game-blacksad-under-the-skin/',
            'official_product', '拟人角色的纽约|爵士配乐和漫画镜头|多人物叙事', '只用照明、人物关系和音乐的观察。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['BS289_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '只按本体里出现的对话、物件和当前已经开放的菜单作答。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'blacksadpc289', '黑猫侦探：深入本质', ['steam-1003890'],
    '《黑猫侦探：深入本质》Steam Windows 本体，游戏原生角色与剧情选择',
    [
        _slot(1, '第一次见面怎么开口', '比较欢迎对方、说清规则和找话题。', [
            ('索尼娅初次推门到事务所', '索尼娅第一次走进事务所。你会先请她坐，还是先问她怎么没敲门？', 'PC EARLY',
             (('先请她坐，有什么事慢慢讲', 'r'), ('先提一句敲门，留一点自己的空间', 'h'))),
            ('确定愿接委托时谈费用', '索尼娅问能不能接委托。你愿意接，收费要现在提，还是办完再谈？', 'PC GUIDE EARLY',
             (('提前讲清收费，免得两个人猜', 'y'), ('等事办完再谈，先让她放心', 'r'))),
            ('唐娜接通事务所电话后谈自己的近况', '唐娜在电话里问近况。你会谈手头生意，还是说自己仍想念娜塔莉娅？', 'EARLY MEMORY',
             (('先谈最近没接到太多活', 'g'), ('把想念娜塔莉娅的事告诉她', 'r'))),
        ]),
        _slot(2, '对话原本想谈什么', '比较从生活开场、务实交换与请人帮忙。', [
            ('餐馆第一回见玛丽的菜单', '第一次到餐馆找玛丽，可以先点汉堡，也可以直说来意。你先选哪句？', 'EARLY GUIDE',
             (('先点吃的，想给街边那位带一份', 'r'), ('先说明来意，把今天的事问了', 'g'))),
            ('拳馆壁电话记者想采访索尼娅', '记者 Weekly 在电话里想请你帮忙约索尼娅。你想怎么接这句话？', 'EARLY GUIDE',
             (('答应帮忙问一声', 'r'), ('先不答应，想把自己的事办清楚', 'g'))),
            ('拳馆给斯米尔诺夫打电话谈人情', '斯米尔诺夫愿意听墨萨德说几句。你会提他欠个人情，还是提两人的旧交？', 'EARLY PUB',
             (('把之前互相帮过的事说清楚', 'p'), ('提起旧交，想请老朋友听一听', 'r'))),
        ]),
        _slot(3, '有人问意见时怎么劝', '比较照顾当事人、维持原习惯和表现真实心情。', [
            ('玛丽问还要不要继续去俱乐部做工', '玛丽说起去拳馆做工的事。你会劝她先别去了，还是照常去？', 'EARLY GUIDE',
             (('劝她先歇一歇，说说自己替她担心的地方', 'r'), ('劝她照常去，别让眼下的事改了自己的打算', 'h'))),
            ('事务所里报纸提到娜塔莉娅', '墨萨德看见提到娜塔莉娅的旧报纸。你想让他怎么想这段旧事？', 'EARLY MEMORY TRAITS',
             (('把它留在心里，想起她也很正常', 'r'), ('想试着走出来，把心思放到眼前', 'g'))),
            ('拳馆杰克可谈乔的萨克斯和鲍比履历', '杰克在拳馆，一边能聊乔吹萨克斯，一边能聊鲍比的拳击生涯。你先问什么？', 'JAKE GUIDE',
             (('问乔吹萨克斯的日子，想认识他另一面', 'r'), ('问鲍比是怎么一步步打到现在的', 'g'))),
        ]),
        _slot(4, '一眼能看的两样东西', '比较看人物、记住环境与给自己一点观察时间。', [
            ('第一次进入俱乐部时的照片与墙画', '邓恩拳馆里，杰克年轻时的相片和乔的壁画都能看。你先走到哪边？', 'EARLY GUIDE',
             (('先看照片，想知道年轻的杰克是什么样', 'r'), ('先看墙画，想看看拳馆怎么纪念乔', 'a'))),
            ('耶鲁住所围巾和柜面相框', '到鲍比的公寓，围巾和柜上的相框都能看。你会先看哪个？', 'MEMORY GUIDE',
             (('先看相框，想认一认站在照片里的人', 'r'), ('先看围巾，想看看这间屋里有什么日常东西', 'p'))),
            ('玛丽客厅里的樱桃派和电视', '玛丽客厅里，猫的感官能留意樱桃派，也能留意电视。你会先看哪样？', 'MEMORY PUB',
             (('先看樱桃派，刚端出来太显眼了', 'h'), ('先看看电视，想从旁边多读一点场景', 'w'))),
        ]),
        _slot(5, '要不要把支线的东西收下来', '比较收卡、看小线索和接着走主线。', [
            ('拳馆看见可能刷新的可收体育卡', '在邓恩拳馆看见一张体育卡，楼上还有事等你。你这时候会收吗？', 'CARDS EARLY',
             (('先收，想给收藏册添张新卡', 'c'), ('先上楼，把刚接到的事情继续做', 'g'))),
            ('在鲍比公寓读书或继续看环境', '鲍比公寓里书架的书能点，其他物件也还没看完。你接下来怎么做？', 'ACH MEMORY CARDS',
             (('先把书点一下，想知道他平常读什么', 'r'), ('先看房里别的东西，把全屋逛完', 'w'))),
            ('名人堂册子可选拳击与棒球', '暂停菜单里的名人堂有拳击和棒球两册。都收到了新卡，你会先翻哪本？', 'PROGRESS CARDS EARLY',
             (('先翻拳击，想把它和今天去的拳馆放在一起看', 's'), ('先看棒球，想先把另一册的空格补一下', 'c'))),
        ]),
        _slot(6, '笔记和推理怎么用', '比较回顾记录、尝试选法和从自己在意的人出发。', [
            ('从玛丽餐馆出来拿到新的笔迹记载', '从餐馆出来，笔记记下玛丽写字的样子。你先翻刚记的内容，还是继续问人？', 'EARLY GUIDE PUB',
             (('先翻笔记，确定它写的是哪一回事', 'game_reference_first'), ('先去和下一位人物说话，把这段接着走', 'r'))),
            ('选择过一次线索未组成结论', '游戏里的推理试过一次，线索仍在。你想马上换卡，还是先重新读一遍？', 'PUB GUIDE',
             (('换一组试试，想看看还会出现什么结论', 'i'), ('先读已有文字，再考虑下一组', 'p'))),
            ('刚完成办公室谈话想看性格或记录', '答完索尼娅的话，菜单里能看笔记，也能看“我的墨萨德”。你先点哪个？', 'TRAITS EARLY PUB',
             (('先看答过这句话之后，性格被记成什么样', 'f'), ('先看笔记，把她委托的事记清楚', 'navigation_information_review'))),
        ]),
        _slot(7, '停一下时从什么地方接回去', '比较连贯游玩、回到已开放的选择和细看收藏。', [
            ('进度漫画页回到已经玩过的委托', '进度漫画页已经有索尼娅开口委托的一格。你想回去换答法，还是继续当前这遍？', 'EARLY PROGRESS',
             (('回到那一格，想看看另一种开场', 'f'), ('继续这一遍，想知道已选的话会带去哪', 's'))),
            ('卡片图像和卡背文字不同用途', '名人堂里刚翻到一张新球员卡。你会先看卡面，还是翻背面的介绍？', 'CARDS PROGRESS',
             (('看卡面，想看看球员和球衣的画法', 'a'), ('翻背面，想知道卡片记了他什么', 'c'))),
            ('已经完成一遍后想看不同尾声', '已经玩过一个尾声。从已开的剧情节点回去，你更想改一次选择，还是重走原来的结局？', 'PROGRESS ACH PC',
             (('换个答法，想知道结尾会多出什么', 'f'), ('留原来的走法，再看一遍自己熟的结尾', 's'))),
        ]),
        _slot(8, '人与人之间先听谁说', '比较主动问候、兑现答应的事和顺着现在的对话。', [
            ('事务所桌上的电话可打给两位熟人', '在事务所拿起电话，唐娜和记者 Weekly 都能拨。你先打给谁？', 'EARLY GUIDE',
             (('先给唐娜打声招呼，想问问家里的近况', 'r'), ('先找记者，把眼下的进展聊清楚', 'g'))),
            ('答应过的采访从索尼娅办公室提起', '你之前答应了帮记者问采访，索尼娅现在有空。会把采访放到这次谈话里吗？', 'GUIDE EARLY',
             (('这就问，事情答应了就说到做到', 'r'), ('先谈她请我做的事，这个话题留一下', 'y'))),
            ('和唐娜分别前哪个话题排在前面', '电话快挂了，唐娜那边还有几句。你会问她工作、问起爸爸，还是好好道别？', 'EARLY MEMORY',
             (('先问找到工作没，想知道她过得怎么样', 'p'), ('问问爸爸有没有消息', 's'), ('先说自己惦记她，再把电话挂掉', 'r'))),
        ]),
        _slot(9, '拳馆让哪一个人更容易记住', '比较人物过去、对工作的看法与场景里的印象。', [
            ('索尼娅接手父亲留下的俱乐部', '索尼娅接过父亲的拳馆以后，你记得的是她怎么撑馆子，还是怎么提起父亲？', 'PC GUIDE ART',
             (('想知道她怎样让拳馆开下去', 'y'), ('记着她提起父亲时说话的样子', 'r'))),
            ('杰克在拳馆重新当教练', '后来再见杰克，他站在拳台上带人训练。你最记得哪一点？', 'COACH EARLY',
             (('眼下还能看到他认真教一件事', 't'), ('想起年轻相片，再看今天这个人的变化', 'r'))),
            ('墙上的乔与杰克年轻相片不同画感', '走进拳馆时先看到墙画，又看到旧相片。后来想到这里，你先想起什么？', 'EARLY ART',
             (('那片有年代感的颜色和墙面', 'a'), ('以前在这里练过的人现在在哪里', 'r'))),
        ]),
        _slot(10, '平常场景里还记住什么', '比较闲聊、环境小物和人物选择。', [
            ('玛丽的家庭餐点', '玛丽家的樱桃派留在桌上。那段最让你记得的是哪件事？', 'MEMORY GUIDE',
             (('像平常到人家做客，有吃的也有闲话', 'h'), ('玛丽在家里的样子和她在餐馆时不同', 'r'))),
            ('耶鲁住所的书和家庭照片', '看过鲍比公寓的书和相片，再听别人说起他时，哪一面留得更久？', 'MEMORY GUIDE CARDS',
             (('在拳馆以外，他也有自己的爱好和生活', 'r'), ('屋里那些摆设让这个地方像真的有人住', 'a'))),
            ('唐娜电话中出现墨萨德的私事', '唐娜打过电话后，你想起墨萨德在办公桌前的样子，哪一面更清楚？', 'EARLY TRAITS',
             (('接活之外，他也有不知怎么说的家事', 'r'), ('他自己是怎么决定把往事放下或留下的', 'f'))),
        ]),
        _slot(11, '不同提示留下的是什么印象', '比较感受人物、跟上叙事和眼前画面。', [
            ('我的墨萨德显示性格变化', '“我的墨萨德”记下性格变化以后，你翻看时最在意什么？', 'TRAITS PUB',
             (('在故事里我什么时候真的对谁上了心', 'r'), ('同一个节点换个答法，记录会怎么动', 'f'))),
            ('餐馆便条的猫感官观察', '餐馆里有便条，小片刻停下来用猫的感官看。你更记得哪一点？', 'EARLY PUB',
             (('突然能注意到原来就在墙上的小东西', 'p'), ('观察按钮一出，整个说话节奏就变了', 'a'))),
            ('漫画进度页中的回顾构图', '游戏把过去的进度排成漫画格。回头看，你更容易从哪里想起整段剧情？', 'PROGRESS ART',
             (('人物站在画面哪儿，表情是什么样', 'a'), ('几格排在一起，想起之前先后遇到谁', 's'))),
        ]),
        _slot(12, '看过结尾后留住哪一点', '比较情节变化、朋友互助与爵士时代感。', [
            ('发生不同结尾时人物选择对照', '两种尾声看完，你更想回想有没有说过哪句不同的话，还是谁最后陪在谁身边？', 'ACH ART PROGRESS',
             (('回去想哪次答话会让结尾变了', 'f'), ('记着最后那几个还愿意陪着别人的人', 'r'))),
            ('记者线回想从电话帮忙到旁边陪着', '玩完后再想起记者 Weekly，哪段相处最想再看一遍？', 'EARLY GUIDE ART',
             (('第一次在电话里请人帮忙，听得出是熟人', 'r'), ('慢慢把各处说法拼在一起，两边才都听全', 'p'))),
            ('1950 年代纽约的爵士声与电影构图', '关掉游戏再想起纽约那几条街，先出来的是爵士乐，还是漫画一样的镜头？', 'ART PC',
             (('先想到爵士声，像还坐在这个城里', 'h'), ('先想到阴影和镜头怎么跟着他走', 'a'))),
        ]),
    ],
    notes=(
        '按原生对白、正式版支持指南和收藏随机规则出题，普通交互以画面实际出现为准。',
        '回到已读节点会从当处继续，后续结果以本次游戏中的实际选择为准。',
    ),
)]
