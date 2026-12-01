"""Solasta II (Steam Windows Early Access, 2975950)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, support, scope):
    return {**source('SO341_' + key, title, url, kind, support, scope), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 简中：《索拉斯塔2》', 'https://store.steampowered.com/app/2975950/Solasta_II/?l=schinese',
            'official_product', '2026 年 3 月 12 日原生 Windows 公开抢先体验；尼奥科斯、四人队、单人和在线合作',
            'PC 抢先体验第 1 章已实装内容，不推演后续章节。'),
    _source('EA', 'Tactical Adventures：抢先体验更新 1 已发布', 'https://www.solasta-game.com/news/232-dev-update-27-early-access-update-1',
            'official_product', '术士、联机、30 个世界事件、属性掷骰、施法材料开关、角色收藏、地图传送点',
            '只采用正式公开分支的功能。'),
    _source('CREATE', 'Tactical Adventures：角色创建与四人组队', 'https://www.solasta-game.com/news/222-dev-update-23-character-creation',
            'official_product', '角色创建、预设队员与自组四人队', '后续的属性掷骰和角色收藏流程用更新 1 核对。'),
    _source('V1', 'Tactical Adventures：抢先体验更新 1 功能说明', 'https://www.solasta-game.com/news/229-early-access-update-1-coming-september-10th',
            'official_product', '掷骰与分配属性、文身和战妆、移除施法成分限制', '发售情况由正式发布公告交叉核对。'),
    _source('COOP', 'Tactical Adventures：合作模式', 'https://www.solasta-game.com/news/230-dev-update-25-multiplayer-mode',
            'official_product', '对话表决与标点；新建战役或沿用既有战役', '联机题仅为可换的情境。'),
    _source('LOCK', 'Tactical Adventures：术士与两名宗主', 'https://www.solasta-game.com/news/231-dev-update-26-warlock-class-spotlight',
            'official_product', '两种术士子职 Time Keeper 和 Dreamer 的主题与效果', '题中仅用于虚构角色身份的偏好。'),
    _source('PATCH', 'Tactical Adventures：公开版 v0.4.5.115401', 'https://www.solasta-game.com/news/237-hotfix-04-v045115401',
            'official_product', '最新可查的补丁状态；第二章和六级上限仍为下一次更新计划', '当前游戏内容依第一章和公开更新区分。'),
    _source('TRAVEL', 'PC Gamer Windows 实玩：尼奥科斯的六角格与家人', 'https://www.pcgamer.com/games/rpg/solasta-2-in-early-access-seems-better-than-the-original-in-every-way-that-matters/',
            'firsthand_gameplay_reference', '地图问号有固定和限时两类、旅途疲劳、家族和四种族', '不使用评测提到的未实装路线图。'),
    _source('FUNERAL', 'Neoseeker 实玩：The Funeral', 'https://www.neoseeker.com/solasta-ii/The_Funeral',
            'firsthand_gameplay_reference', '兰德里、旧修道院、路旁文书、暗洞光源、第一次短休和家族身份选项', '保留虚构冒险的阅读及管理选择。'),
    _source('PACT', 'Into Indie Games 实玩：科尔沃尔家族葬礼', 'https://intoindiegames.com/walkthroughs/solasta-2-walkthrough-the-funeral/',
            'firsthand_gameplay_reference', '玛欣的葬礼商人、玛莱克的契约可以追问或直接答应', '拒绝后不能继续当前故事，相关选项不进入问卷。'),
    _source('CITY', 'Neoseeker 实玩：第一章城镇与分流', 'https://www.neoseeker.com/solasta-ii/Full_Act_1_Overview',
            'firsthand_gameplay_reference', '酒馆长休、城镇告示板、莉埃拉能交易和谈多卡丝、装备摊', '只对比同城已经开放的地点。'),
    _source('WIND', 'Neoseeker 实玩：The Wind People', 'https://www.neoseeker.com/solasta-ii/The_Wind_People',
            'firsthand_gameplay_reference', '塔梅什营地的商人、兄妹、塞西娜的留言、酒馆里的实际对话分支', '不把说话调性写成新的结局。'),
    _source('CAMP', 'Into Indie Games 实玩：风之民与库切扎', 'https://intoindiegames.com/walkthroughs/solasta-2-walkthrough-the-wind-people-the-heart-of-kucheza/',
            'firsthand_gameplay_reference', '营火长休、塞西娜、塔恩格里、神龛、塞西娜留下的消息', '以游戏内剧情和管理为限。'),
    _source('TEMPLE', 'Neoseeker 实玩：The Hearth of Kucheza', 'https://www.neoseeker.com/solasta-ii/The_Hearth_of_Kucheza',
            'firsthand_gameplay_reference', '神殿星晶、墙上刻文和星图穹顶；守卫卖药水；塞西娜观察', '不提供谜底的完整操作步骤。'),
    _source('HARBOR', 'Neoseeker 实玩：The Haunted Harbor', 'https://www.neoseeker.com/solasta-ii/The_Haunted_Harbor',
            'firsthand_gameplay_reference', '老港的幽灵声音、加尔达拉丝的日记、海边的脚印与晚间退潮', '不询问战斗操作。'),
    _source('BOK', 'Neoseeker 实玩：Apprentice Adventurer', 'https://www.neoseeker.com/solasta-ii/Apprentice_Adventurer',
            'firsthand_gameplay_reference', '波克失落的公会戒指、可读便条和凯尔马告示板', '优先顺序是玩家选择，不写成排他的剧情分支。'),
    _source('JEERA', 'Neoseeker 实玩：Jeera’s Secret', 'https://www.neoseeker.com/solasta-ii/Jeera%27s_Secret',
            'firsthand_gameplay_reference', '与达米昂会合后可追问监督者，或掷说服查问盒子', '限定达米昂在场且能对话。'),
    _source('JEFF', 'Solasta II Wiki 实玩任务条目：Just an Old Book and a Bauble', 'https://solasta2.wiki.gg/wiki/Just_an_Old_Book_and_a_Bauble',
            'firsthand_gameplay_reference', '杰布法在市集可立即请入队或稍后再来，议酬选择、历史检定与营地', '问卷不要求完成尚未开放的 Jade 支线。'),
    _source('TASK', 'Solasta II Wiki 实玩任务分类与地图追踪', 'https://solasta2.wiki.gg/wiki/Quests',
            'firsthand_gameplay_reference', '科尔沃尔家族线、两张告示板任务与同时追踪至多三个任务', '比较已经接取、有可标记地点的任务。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, prompt, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['SO341_' + key for key in references.split()], 'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '以 Steam Windows《索拉斯塔2》已开放的抢先体验内容作答，没体验过可以换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'solasta2pc341', '索拉斯塔2', ['steam-2975950'],
    'Tactical Adventures 的 Steam Windows 本体抢先体验。第一章已开放内容和公开更新 1，无需购买支持者拓展包。',
    [
        _slot(1, '给科尔沃尔一家组队', '比较预设开局、自组、点数与随机属性。', [
            ('队伍选择页四个收养兄妹从零组建', '四个兄妹还没定。你会先用预设队伍去见兰德里，还是自己把四个角色一个个捏出来？', 'CREATE FUNERAL',
             [('先用预设开场，想早点见到这家人', 's'), ('自己组队，让四个人的技能互补', 'b')]),
            ('六项能力值创建时的掷骰与点数', '给队里负责跟人谈判的那位定属性，你会直接分点数，还是掷骰，再看结果怎么分？', 'EA V1',
             [('自己分点数，先保住想要的长处', 'b'), ('让骰子帮我决定这人适合干什么', 'i')]),
            ('角色编辑返回当前队伍和收藏分别可选', '捏好了一个兄妹。你会只把他用在这次队伍里，还是存进角色收藏，下回还能选？', 'EA',
             [('应用到这次冒险，跟这队人一起走', 'r'), ('存进角色收藏，以后再组队也能带上', 'c')]),
        ]),
        _slot(2, '让队员更像你想象的人', '比较家族身份、虚构宗主和外观。', [
            ('第一次短休后分配家族说话身份', '兰德里歇完脚后，要给兄妹们挑家里的角色。你的决定会更看他们的职业，还是你给他们想的性格？', 'FUNERAL',
             [('先想每个职业在队里负责什么', 'b'), ('按我想象的兄妹性格来分', 'r')]),
            ('术士选择时光守护者与织梦题材', '给术士选宗主时，你更想让他签一份操纵时间的契约，还是跟梦境打交道？', 'LOCK EA',
             [('选与时间有关的契约，喜欢这个设定', 'r'), ('选梦境，想看看这些法术是什么样', 'w')]),
            ('更新一改变四兄妹脸部外观的取舍', '捏科尔沃尔家的兄妹时，你会让几个人有相似的发型，还是给他们各挑一套不同的战妆？', 'V1 EA TRAVEL',
             [('给他们留点相似的地方，一看就是一家人', 'r'), ('战妆拉开区别，四个人一眼就能认出来', 'a')]),
        ]),
        _slot(3, '从港湾走到葬礼', '比较先读场景、推进故事和随手准备。', [
            ('第一次见兰德里前路口有战争文书', '在旧修道院外看见兰德里，也看到岔路边的战争文书。你会先翻书，还是直接去打招呼？', 'FUNERAL',
             [('读完那页再去，想知道这里以前的事', 'c'), ('先跟兰德里说话，好久没见了', 'o')]),
            ('过海湾的暗洞可以由装备的提灯或光亮法术照明', '跟兰德里进暗洞时，队里既有提灯也会光亮术。你会用哪种来照路？', 'FUNERAL',
             [('用提灯，进洞就能亮起来', 'y'), ('用光亮术，想试试队员的新戏法', 'i')]),
            ('葬礼人群一边是商人与书另一边是剧情', '快到玛欣的葬礼了，外面还有商人。你会先看看能不能把多余的东西卖掉，还是直接去参加仪式？', 'PACT',
             [('先清一清背包，离开这里前顺手处理', 'y'), ('直接去送别玛欣，这一趟就为了她', 's')]),
        ]),
        _slot(4, '歇一会儿还是再走一段', '比较恢复资源、地图探索与路线上限。', [
            ('尼奥科斯限时问号出现且队伍疲劳', '尼奥科斯地图上冒出一个会消失的问号，队伍已经累了。你会赶去看看，还是先长休？', 'TRAVEL',
             [('再走一段，错过这次可能就看不到了', 'w'), ('先长休，下段路从状态好的时候开始', 'y')]),
            ('兰德里的短休界面内消耗生命骰', '兰德里提议短休。受伤的队员还能花生命骰，你会现在掷骰补血，还是把骰子留到下次？', 'FUNERAL PACT',
             [('现在补，继续走之前先稳一稳', 'y'), ('先把骰子留着，晚点也许用得上', 'b')]),
            ('第二次返凯尔马酒馆当下可逛或住店', '进了凯尔马，旅馆能住，装备摊也开着。你会先花钱长休，还是先去市场看要换什么？', 'CITY',
             [('先住店，把状态恢复了再逛', 'h'), ('先逛市场，看看这笔钱留给什么划算', 'b')]),
        ]),
        _slot(5, '怎么回人家的话', '比较原场景里能表达的态度与关系取舍。', [
            ('玛莱克提出契约后可以问一次内容或答应', '玛莱克要你接下玛欣留下的契约。你会当场答应，还是先问契约到底是什么？', 'PACT',
             [('先答应，家人的事要紧', 's'), ('先问清楚，想知道自己要接下什么', 'p')]),
            ('塞西娜在酒馆相见并给出不同合作态度', '在酒馆见到塞西娜，她想知道你跟风之民合作的理由。你会说支持他们的目标，还是说队伍需要盟友？', 'WIND',
             [('告诉她我们认同他们想做的事', 's'), ('坦白说我们现在需要盟友', 'o')]),
            ('达米昂恢复交谈后可选择问上司或问盒内物件', '能和达米昂好好说话后，你会先问他的上司是谁，还是先试着说服他讲讲盒子里装了什么？', 'JEERA',
             [('先问上司，弄清谁让他来这里', 's'), ('问盒子的内容，想弄懂眼前的线索', 'p')]),
        ]),
        _slot(6, '线索在手里，决定先跟哪一条', '比较任务清理、文书与环境信息。', [
            ('在凯尔马找到莉埃拉并选择交易或询问', '凯尔马的莉埃拉既卖植物，又知道多卡丝。你找到她会先打开商店，还是先问多卡丝的事？', 'CITY',
             [('先看她货架上有什么，正好补物资', 'y'), ('先问多卡丝的事，来都来了', 's')]),
            ('波克的戒指和折好的便条同时已入背包', '找到波克的公会戒指和便条后，你会先读便条找后续线索，还是回凯尔马把戒指交了？', 'BOK',
             [('先读便条，想知道他还约见了谁', 'p'), ('先还戒指，把告示板上这件事办完', 'q')]),
            ('追踪任务有上限且老港和学徒两条均已接', '任务栏只剩一个追踪位，怪蘑菇和冒险者学徒的委托都在手上。你会先标哪条？', 'CITY TASK BOK HARBOR',
             [('怪蘑菇，想去退潮后的老港找一找', 'w'), ('冒险者学徒，想把公会戒指的事做完', 'q')]),
        ]),
        _slot(7, '走进有故事的地方', '比较看环境、翻文书、休息触发与同伴内容。', [
            ('老港收录幽灵日记及码头现场两个顺序', '进了老港，屋里有加尔达拉丝的日记，码头上传来动静。你会先读日记，还是先到码头看一眼？', 'HARBOR',
             [('先读日记，弄明白她为什么在这儿', 's'), ('先去码头，亲眼看看水里是什么', 'w')]),
            ('塔梅什营地去火边长休前商人仍可来往', '塔梅什营地可以就地休息，商人阿克法也在。你会趁天还没黑先看他卖什么，还是直接去营火边长休？', 'WIND CAMP',
             [('问问阿克法有些什么，能用的先备上', 'y'), ('去营火旁过一夜，明天再接着办事', 'h')]),
            ('库切扎神殿进入已开放的星晶房间前后', '到库切扎神殿的穹顶下，你会先读墙上的字，还是先去侧室找能放进机关的星晶？', 'TEMPLE',
             [('先读墙上的字，再想它跟星图怎么对上', 'p'), ('先去侧室挨个看看，找齐东西再回来', 'w')]),
        ]),
        _slot(8, '让人同行，或让游戏少挡一步', '比较队员加入时机、规则自由和在线沟通。', [
            ('凯尔马市集杰布法首次求助的时机有分支', '杰布法请你送她回塔梅什营地。你会现在请她入队，还是先忙完城里的事再接她？', 'JEFF CITY',
             [('现在带上她，她都已经开口拜托了', 'o'), ('晚一点来接，先把凯尔马的事办完', 'q')]),
            ('开放规则设置的施法成分要求', '这次带了两个施法者。设置里能关掉施法成分的要求，你会保留规则，还是关掉让施法更省心？', 'EA V1',
             [('保留，我喜欢多考虑一步再用法术', 'b'), ('关掉，想把注意力放在探索和对话上', 'w')]),
            ('已有战役和新建战役都能开合作', '朋友第一次来联机。你会让他加入你在尼奥科斯的队伍，还是一起捏支新队从葬礼开场？', 'COOP EA',
             [('加入已有战役，让他看看我走到哪了', 'g'), ('从头开档，组队和剧情都一起决定', 'o')]),
        ]),
        _slot(9, '先记得家里的谁', '回顾开局兄妹、老友与家族承诺。', [
            ('葬礼开场运送雕像时四人被往日熟人认出', '刚开场，搬雕像的人认出了这群孤儿院旧生。你更容易记住雕像那一幕，还是他们回到老地方的反应？', 'FUNERAL',
             [('雕像经过的画面，开场一下就有了地方感', 'a'), ('他们重回旧地的反应，像真有一段共同往事', 's')]),
            ('兰德里在海湾说起里卡德已在庙里', '兰德里带路去葬礼那段，更吸引你的是他提起里卡德，还是小队开始在海湾找路？', 'FUNERAL',
             [('他提起里卡德，我想快点见到这个人', 's'), ('沿海湾找路，这里比看上去好走也更有意思', 'w')]),
            ('旅途大地图的寻姐动机与可选路线', '为里卡德寻找多卡丝的途中，你更想继续追家里的线索，还是会被路过的一个个地方带走注意力？', 'TRAVEL PC',
             [('多卡丝的线索，想知道这一家会走到哪里', 's'), ('地图上的不同地方，越绕越想看', 'w')]),
        ]),
        _slot(10, '从别人的家看到什么', '回顾塔梅什角色态度、城镇行市和营地关系。', [
            ('塔梅什兄妹和风中营地景物', '塔梅什营地留给你的印象，更多是围着火堆说话的兄妹，还是一走近营地就能看到的风？', 'WIND CAMP',
             [('是那对兄妹，他们让营地像有人生活的地方', 'o'), ('是营地的风，一眼就知道这里跟城里不一样', 'a')]),
            ('在塔梅什发现塞西娜没有留在原地', '回去找塞西娜却只发现她留的消息。你更在意她为什么没等你，还是她把下一站指回了凯尔马？', 'WIND CAMP',
             [('她为什么提前走，我更想知道她当时怎么想', 's'), ('下一站是凯尔马，想马上把这条线追下去', 'q')]),
            ('凯尔马经酒馆后自由逛告示板与市场', '刚能在凯尔马自由走动时，你更记得酒馆西边的告示板，还是有人招呼你买装备的市场？', 'CITY',
             [('告示板，翻上去就想找一件闲事做', 'q'), ('市场，想看摊位和人怎么把城市撑起来', 'a')]),
        ]),
        _slot(11, '地图上哪段值得绕回去', '回顾特殊地点、故事道具与谜题印象。', [
            ('潮落老港出现脚印与潮间地', '老港退潮那段，你更记得足迹通向水里，还是歇到晚上之后突然露出来的岸边？', 'HARBOR',
             [('那串脚印，让我想拼出之前发生的事', 'p'), ('原来走不到的岸边，一露出来我就想过去', 'w')]),
            ('杰布法买到的西克拉斯遗物被解释', '杰布法谈起买来的西克拉斯旧物时，你更好奇东西是做什么的，还是她为什么愿意冒险带回去？', 'JEFF WIND',
             [('先想弄懂这些旧东西是什么', 'c'), ('想知道这事对她和营地意味着什么', 's')]),
            ('凯尔马王宫的书与里卡德对话记忆', '凯尔马王宫那趟，你更记得里卡德跟家里人的谈话，还是临走前能翻到的那几本书？', 'CITY TRAVEL',
             [('那段家人对话，更想听完他还有什么没说', 's'), ('王宫的书，喜欢自己翻出来的背景', 'c')]),
        ]),
        _slot(12, '接下来最想延续哪种体验', '回顾星图、骰子和联机参与感。', [
            ('神殿穹顶观察星图时有视觉与声音反馈', '库切扎穹顶的星图对好以后，你记得更清楚的是亮起来的图案，还是到位时响的一声？', 'TEMPLE CAMP',
             [('亮起来的图案，整个穹顶像突然活了', 'a'), ('响的那一声，立刻知道先前猜得没错', 'f')]),
            ('叙事检定在对话回应前揭示骰子判定结果', '对话里检定出结果的那一刻，你更喜欢先看骰子过没过，还是忍不住想听对方接下来怎么说？', 'PC PATCH',
             [('先看骰子，想知道这次准备起了多大作用', 'f'), ('先听对面说什么，失手有时反而好看', 's')]),
            ('联机远征后回想对话表决与标出地图位置', '跟朋友走过尼奥科斯后，你更爱聊投票选话那一刻，还是有人在地图上标出发现的时候？', 'COOP EA',
             [('投票选话，才知道大家想把队伍带去哪边', 'o'), ('标地图的瞬间，好像突然有了新地方可去', 'w')]),
        ]),
    ],
    SOURCES,
)]
