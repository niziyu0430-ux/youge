"""Dragon Age II: Ultimate Edition (Steam Windows, 1238040)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('DA331_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam：《龙腾世纪II》终极版',
            'https://store.steampowered.com/app/1238040/__II/?l=schinese', 'official_product',
            'Windows 终极版、本体诸幕、流亡王子、遗产、刺客印记和黑市',
            '主问题用本体；明确标记额外章节。'),
    _source('DEV', 'EA 正式作品页：霍克的经历',
            'https://www.ea.com/games/dragon-age/dragon-age-2', 'official_product',
            '霍克一家抵达柯克沃、同伴和城市多年的故事',
            '以二代为准。'),
    _source('MAN', 'EA Windows 手册：对话、队伍和游戏菜单',
            'https://eaassets-a.akamaihd.net/eahelp/manuals/dragon-age-ii-manuals_PC.pdf',
            'official_manual', '主角开档、三种主对话语气、调查、百科、地图、角色关系、配方与存档',
            '只采用二代 PC 菜单。'),
    _source('ACT1', 'Prima 二代故事第一幕实玩',
            'https://primagames.com/eguides/dragon-age-ii-eguide/walkthrough/act-one-quests/main-plot-quests',
            'firsthand_gameplay_reference', '甘姆伦住处、旧信件、瓦里克酒馆、巴特兰德和深路探险投资',
            '只取非暴力情节与玩家选择。'),
    _source('CITY', 'Dragon Age II 本体城镇地图条目实录',
            'https://dragonage.fandom.com/wiki/Codex_entry:World_Map_(Dragon_Age_II)',
            'firsthand_gameplay_reference', '城市同一地图可选择白天、夜间、自由境',
            '只说明游戏界面。'),
    _source('CAST', 'BioWare 原版实玩章节与人物手册',
            'https://na.llnet.bioware.cdn.ea.com/u/f/eagames/bioware/dragonage2/assets/content/info/strategy/piggyback_guide-en.pdf',
            'official_manual', '瓦里克叙述、霍克家人、三种语气方向、队伍关系和百科',
            '仅采用普通对话与叙事内容。'),
    _source('COMP1', 'Prima 正式本体第一幕同伴实玩',
            'https://primagames.com/eguides/dragon-age-ii-eguide/walkthrough/act-one-quests/companion-quests',
            'firsthand_gameplay_reference', '瓦里克的白天酒馆、同伴地图位置与早期对话',
            '不涉及真实暴力、武器或入侵。'),
    _source('COMP2', 'Prima 正式本体第二幕同伴实玩',
            'https://primagames.com/eguides/dragon-age-ii-eguide/walkthrough/act-two-quests/companion-quests',
            'firsthand_gameplay_reference', '艾芙琳、唐尼克在夜晚酒馆，瓦里克谈家事、塞巴斯蒂安可选',
            '仅用非暴力场景或对话之前可选择的活动。'),
    _source('ROAD', '本体对话记录：艾芙琳与唐尼克',
            'https://dragonage.fandom.com/wiki/The_Long_Road_(Dragon_Age_II)',
            'firsthand_gameplay_reference', '艾芙琳表达顾虑后可以正经安抚或开玩笑',
            '只引用这段普通对白的选择。'),
    _source('FRIEND', 'Prima 本体实玩：友谊与对立机制',
            'https://primagames.com/eguides/dragon-age-ii-eguide/essentials/strategy-analysis/friendship-rivalry',
            'firsthand_gameplay_reference', '支持与意见分歧都能积累关系，以及送礼、同伴反应',
            '只解释游戏数值和虚构人物反馈。'),
    _source('GIFT', '二代实玩：送礼任务和物件截图',
            'https://dragonage.fandom.com/wiki/Gifts_(Dragon_Age_II)',
            'firsthand_gameplay_reference', '瓦里克的家族印戒和梅丽尔的木戒指',
            '不用找到道具的对抗或路径，题目直接设定已拿到。'),
    _source('DLC', '终极版附加内容官方 Steam 页面',
            'https://store.steampowered.com/dlc/1238040/Dragon_Age_II_Ultimate_Edition/',
            'official_product', '黑市、遗产和刺客印记关联本作',
            '附加体验只作为可换题。'),
    _source('MIRROR', 'Dragon Age II 黑市实玩截图',
            'https://www.gamepressure.com/dragonageii/the-black-emporium/z32e75',
            'firsthand_gameplay_reference', '霍克可用镜子调整外观，黑市店面可查看配方',
            '与审判篇同名地点区分。'),
    _source('TALLIS', '二代扩展《刺客印记》正式版对白实录',
            'https://www.youtube.com/watch?v=MXfoF3O_6Yg',
            'firsthand_gameplay_reference', '塔利斯、奥莱庄园宴会的交谈与画面',
            '只取虚构对白和环境观感。'),
    _source('RUN', 'Dragon Age II 本体 Windows 正式版开篇实录',
            'https://www.youtube.com/watch?v=pVpTWylg1Rw',
            'firsthand_gameplay_reference', '瓦里克与卡珊德拉开场、角色创建、逃难和抵达柯克沃',
            '不提供具体对抗或危险建议。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, prompt, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['DA331_' + key for key in references.split()], 'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam《龙腾世纪II》终极版已经玩过的经历作答。没体验过可换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'dragonage2ultimatepc331', '龙腾世纪II 终极版', ['steam-1238040'],
    'BioWare 的 Dragon Age II Steam Windows 终极版，题包以柯克沃本体为主。',
    [
        _slot(1, '柯克沃今天怎么走', '比较找人、完成当前目标及绕路观察城市。', [
            ('低城区从舅舅家到白天酒馆', '白天从甘姆伦家出门，瓦里克在酒馆等着。你会直奔酒馆，还是先把低城没逛的地方走一遍？', 'PC DEV ACT1 COMP1 CITY',
             [('去酒馆，想早点听瓦里克怎么说', 'r'), ('先逛低城，刚来还没弄清周围有什么', 'w')]),
            ('地图夜晚选唐尼克日常约见', '地图上已经能去夜晚的绞死鬼酒馆见唐尼克。你会先赴约，还是留在白天做原本的事？', 'COMP2 CITY MAN',
             [('先去见唐尼克，想帮艾芙琳把话说开', 'r'), ('把白天的事先结了，下次切到夜晚再去', 'q')]),
            ('自由境和白天高城两个同开页', '到了能去自由境的时候，白天的高城也能选。哪个地方会先让你点地图？', 'CITY MAN ACT1',
             [('去自由境，想先看看城外是什么样', 'w'), ('去高城，先对一下还有哪几件事没做', 'q')]),
        ]),
        _slot(2, '会先问清还是选一种语气', '辨别补信息、缓和气氛和扮演自己的霍克。', [
            ('白天首次遇瓦里克答复与调查', '头一次在酒馆跟瓦里克谈深路，你会先问问这次打算怎么安排，还是尽快让他讲后面的事？', 'ACT1 COMP1 MAN',
             [('先问，想弄明白他哥哥和这件事的关系', 'p'), ('接着聊，我想先知道他们接下来想做什么', 'g')]),
            ('帮艾芙琳谈唐尼克之后的语气', '艾芙琳为唐尼克的事发愁。你会正经劝她别多想，还是先开句玩笑？', 'COMP2 MAN ROAD',
             [('劝她别多想，想让她放心把话讲完', 'r'), ('先轻松说两句，让这段不那么僵', 'i')]),
            ('对话轮同显外交轻松强硬的选择', '重玩霍克时，碰到三种语气都能选的对话。你会保持一贯口气，还是按面前是谁再变？', 'MAN CAST RUN',
             [('保持一种口气，想把这版霍克演到底', 'r'), ('看对方是谁，想试出不同的反应', 'i')]),
        ]),
        _slot(3, '同伴的事排在第几件', '观察关注个人、重视任务或立即留下好意。', [
            ('瓦里克提出家事且城中有已接任务', '瓦里克在绞死鬼酒馆提到家里的事。你会先接他的这条，还是把日志里已接的任务办掉？', 'COMP2 ACT1 MAN',
             [('先帮瓦里克，想知道他不常提的那一面', 'r'), ('先做接过的，清出时间再专心看他的事', 'q')]),
            ('梅丽尔木戒指已经入手', '给梅丽尔的木戒指已经到手。你要现在经过低城去见她，还是让礼物跟着队伍再走一段？', 'GIFT FRIEND MAN',
             [('先去送，想看看她认出戒指时的样子', 'r'), ('先做手头这段，回低城时再见她', 'q')]),
            ('瓦里克家族印戒与下一次做任务', '拿到了瓦里克的家族印戒。下回见面，你会先把戒指给他，还是先聊你们手里的事？', 'GIFT FRIEND COMP2',
             [('先给戒指，想听这个家族为什么留下它', 's'), ('先聊手头的事，礼物等话说完再给', 'q')]),
        ]),
        _slot(4, '队伍这趟带谁', '区分听不同伙伴、试新配置与沿用熟悉队。', [
            ('在甘姆伦家能换从低城出发的阵容', '从甘姆伦家出发前能换队员。你会带上还不熟的伙伴听听一路的聊天，还是用已经习惯的那队？', 'ACT1 MAN FRIEND',
             [('换个新伙伴，想听他跟别人说些什么', 'o'), ('继续原队，手头几个人刚有点默契', 't')]),
            ('已接艾芙琳任务从地图选队形', '艾芙琳的事情告一段落后要再选队。你会继续带她去下个地点，还是换个一直坐冷板凳的人？', 'COMP2 MAN CAST',
             [('继续带她，我想知道她之后还会说什么', 'r'), ('换一个，看看不常带的人能添些什么', 'b')]),
            ('终极版开刺客印记之前选小队', '《刺客印记》开篇让你选去庄园的伙伴。你会带熟悉的人，还是挑一个想看他与塔利斯说话的人？', 'PC DLC TALLIS',
             [('带原班人马，想保留平时的队伍感觉', 't'), ('换个人，想知道他和塔利斯见面会怎样', 'o')]),
        ]),
        _slot(5, '资源先给一个地方', '区分以配方试组合、保持周转和投资长线。', [
            ('深路需要资金和之前的地图', '巴特兰德在等深路探险的那笔钱。你会先把钱存够，还是用一部分给队伍加装备？', 'ACT1 MAN',
             [('先攒够，想尽快把探险这一章打开', 'g'), ('先买几件需要的，手里跑的任务更顺', 'b')]),
            ('自家配方页面能查看已登记资源', '回到住处，配方栏已经开了新项目。你会先看能做的东西，还是出门看看有没有没登记的材料？', 'MAN CAST',
             [('先看现在能做什么，不想白跑一趟', 'y'), ('先走出去，想把地图上的材料多认几种', 'w')]),
            ('终极版黑市配方和换外观同场', '黑市里有换外观的镜子，也有卖配方的柜台。你想先停在哪边？', 'PC DLC MIRROR',
             [('先照镜子，把霍克的样子再捏一遍', 'a'), ('先看配方，这趟想找到队里能用的东西', 'b')]),
        ]),
        _slot(6, '旧记录是哪一页值得看', '比较回顾主线、城市资料和行动进度。', [
            ('低城甘姆伦住处桌上来信与外出', '回甘姆伦家，书桌有封从外面来的信。你会先读这封，还是按外面的任务标记走？', 'ACT1 MAN',
             [('读完，想知道谁从这里联系上霍克', 's'), ('先去标记，信等下次进门再看', 'q')]),
            ('切换白天夜晚前查百科或任务日志', '柯克沃刚能从地图切到夜晚。你会先翻百科弄清新地名，还是打开放到一半的任务？', 'CITY MAN ACT1',
             [('先翻百科，想知道地图这些名字从哪来', 's'), ('看任务，想知道天黑以后能完成哪件', 'q')]),
            ('第一幕回城去找艾芙琳完成同伴任务', '帮艾芙琳办完第一幕的差事，回城能跟她说话了。你会先存一下，还是直接听她怎么答？', 'MAN FRIEND COMP1',
             [('先存一份，日后想回来还能找到这段', 'y'), ('直接聊，想听艾芙琳第一句怎么说', 'r')]),
        ]),
        _slot(7, '霍克的样子由谁先定', '辨别保持熟悉角色、走新角度与建立长线。', [
            ('创建页面默认外观与自定义', '柯克沃故事开档页能用默认霍克，也能自己改外观。第一次进去，你会选哪种？', 'MAN CAST RUN',
             [('按默认进，想早点看霍克一家发生什么', 's'), ('自己改，想让这次霍克一眼就认得出来', 'a')]),
            ('PC 新一轮既可以导入序章记录也可选预设', '重开霍克时，手上已有《起源》存档，也可用二代预设历史。你会选哪个？', 'MAN CAST',
             [('导入旧档，想看以前那趟在二代怎么被提到', 's'), ('用个预设，想看看没经历过的背景', 'w')]),
            ('同伴页熟练队与自动配置调整', '同伴设置页能沿用原本的行动方案，也能自己调。出城前你想怎么做？', 'MAN CAST',
             [('沿用，想把时间花在队友聊天和任务上', 'r'), ('自己调几项，想看看队伍跑起来有什么变化', 'b')]),
        ]),
        _slot(8, '关系页挑哪一步', '区分保持角色选择、留意同伴反应与补伙伴故事。', [
            ('好友和对立都能继续推进', '一位同伴对霍克有明显不同意见。你会让霍克坚持自己，还是试着采用同伴那边的说法？', 'MAN FRIEND CAST',
             [('照霍克的想法答，看看分歧会把关系带去哪', 'r'), ('顺着同伴说，想听他愿意往下讲什么', 'o')]),
            ('第二幕瓦里克聊霍克的传闻前可自由行动', '瓦里克有一段关于霍克的传闻想说，主线也能回报。霍克会先去哪边？', 'COMP2 ACT1 CAST',
             [('先去酒馆，想知道瓦里克听到了什么', 'r'), ('先回报主线，想知道下一个目标是什么', 'g')]),
            ('流亡王子在可游玩的章节可以查委托', '有《流亡王子》时，第二幕能继续塞巴斯蒂安的任务。你会先接上这条，还是先看本体其他同伴？', 'PC DLC COMP2',
             [('先找塞巴斯蒂安，想听他在那两种身份之间怎么想', 's'), ('先找更熟的同伴，想把之前的关系聊完', 'r')]),
        ]),
        _slot(9, '开始就有两个人在讲霍克', '观察角色动机、讲述里留白和叙事角度。', [
            ('瓦里克给卡珊德拉讲开场', '开篇瓦里克开始讲霍克时，你先注意到他怎么编排这个故事，还是卡珊德拉为什么要追问？', 'CAST DEV RUN',
             [('先好奇瓦里克讲的哪些会夸张一点', 's'), ('先关心卡珊德拉为什么非听这段不可', 'r')]),
            ('霍克家人在城外等着进柯克沃', '霍克一家刚到城门外，你更记得他们之间的样子，还是想到这座城会怎样接纳他们？', 'PC DEV RUN ACT1',
             [('更记得一家人刚到时互相说了什么', 'r'), ('那时最想知道他们能不能在这城落脚', 's')]),
            ('甘姆伦的住处与旧家故事', '进甘姆伦家那段，你更在意舅舅这个人，还是开始好奇霍克一家以前的住处？', 'ACT1 CAST RUN',
             [('想知道甘姆伦平时究竟是怎样的人', 'r'), ('更想从这些人说的话拼出一家人的过去', 's')]),
        ]),
        _slot(10, '记住的是街景还是里面的人', '比较环境、当日故事和城市长期印象。', [
            ('白天高城和晚上低城的反差', '从白天的高城走到夜晚的低城，你更记得气氛变了，还是同一座城各处的人原来过得很不同？', 'CITY ACT1 DEV',
             [('脑中先是亮街和黑巷之间的变化', 'a'), ('更记得走到另一头听见完全不同的故事', 'r')]),
            ('多次回酒馆辨出熟悉角落', '一次次回绞死鬼酒馆，你最记得是随时能碰熟人，还是不看地图也知道他们坐哪？', 'COMP1 COMP2 CITY',
             [('喜欢每次回来总能和熟人说上话', 'o'), ('喜欢很熟悉那一块，进去不必再找路', 't')]),
            ('塔利斯带进奥莱庄园后的所见', '《刺客印记》里塔利斯来到奥莱庄园，你更记得她跟人相处的样子，还是庄园里来客和布置？', 'TALLIS DLC PC',
             [('想起她开始说话时露出的那一面', 'r'), ('更记得四周布置和柯克沃完全不同', 'a')]),
        ]),
        _slot(11, '同伴的立场怎么留在脑子里', '区分相处回馈、剧情观察和角色扮演。', [
            ('首次关系栏发生清楚变化', '第一次发现同伴关系变动，你更记得是什么回答引起的，还是马上想知道以后会怎么相处？', 'MAN FRIEND CAST',
             [('想回去看那时回了一句什么', 'f'), ('更惦记他以后会不会又提起这个话题', 'r')]),
            ('艾芙琳终于自己和唐尼克说话', '艾芙琳和唐尼克终于能自己说上话时，你的印象停在她的表情，还是霍克之前替她跑的几站？', 'COMP2 FRIEND',
             [('更记得她面对唐尼克时突然换了样子', 'r'), ('最记得前面的事情最后串在一起了', 'q')]),
            ('瓦里克开始聊家事前后的不同', '瓦里克讲过家里的事以后，你更记得他不像平时那么轻松，还是懂了他为何替霍克讲故事？', 'COMP2 CAST FRIEND',
             [('最记得他这回少了平常的玩笑', 'r'), ('这时才开始想通故事为什么由他说', 's')]),
        ]),
        _slot(12, '重开霍克最想看多大变化', '比较保留世界、探索未出现内容和重新扮演。', [
            ('柯克沃经过几幕回到相同城段', '隔了几年再回柯克沃熟悉的街，你更爱观察城市外貌的变化，还是想看看老朋友如今怎么说话？', 'PC DEV CITY RUN',
             [('想找这个地方几年间变了哪些样子', 'a'), ('想知道这些人记不记得当年怎么认识', 'r')]),
            ('第二轮选不同的对话倾向', '第二次开霍克，会回到以前聊过的人面前。你更想试另一种语气，还是把之前漏问的内容补上？', 'MAN CAST FRIEND',
             [('想换一种说话方式，看角色会成什么样', 'r'), ('想把遗漏的问题问到，看看多出什么故事', 's')]),
            ('重回黑市见镜子和陈列', '回想第一次逛黑市，你更记得那面能换脸的镜子，还是柜台摆着许多平时见不到的东西？', 'DLC MIRROR PC',
             [('想再用一次镜子，看新的霍克长什么样', 'a'), ('更喜欢仔细翻柜台里的罕见小物件', 'c')]),
        ]),
    ],
)]
