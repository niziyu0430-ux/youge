"""Judgment Remastered (Steam 2058180): cases and daily life in Kamurocho."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {
        **source('JUD252_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source('PC', 'Steam 简中商店：审判之眼 Remastered Windows 版',
            'https://store.steampowered.com/app/2058180/___Remastered/?curator_clanid=43430280&l=schinese',
            'official_product', 'App 2058180、Windows、简中正式产品名、单人|八神隆之与神室町',
            '题材仅初代重制版。套装中的 Lost Judgment 和海藤正治事件簿是其他内容。'),
    _source('SEGA', 'SEGA 简中重制版介绍：角色、调查与小游戏',
            'https://asia.sega.com/ryu-ga-gotoku/judgeeyes/cn/', 'official_product',
            '八神的律师过往、源田、新谷及神室町案件|搜查模式、证据提交、委托、无人机竞速、CLUB SEGA 与 VR 双六',
            '比较重制版本体的剧情共通内容和中文名称，不采用 PS4 或其他主机的独占环节及按钮。'),
    _source('CASE', 'SEGA 官方：三个支线委托入口',
            'https://judgment.sega.com/judgeeyes/adventure/sidecase.html', 'official_game_system',
            '八神事务所留言板、城崎沙织、BAR Tender 老板均有支线来源|支线提供现金和 SP，街头也可能触发委托',
            '仅在已解锁、菜单已显示的委托上安排选择；不介绍任何跟踪、开锁或其他现实可迁移操作。'),
    _source('FRIEND', 'SEGA 官方繁中：好友事件与九州一番星',
            'https://asia.sega.com/ryu-ga-gotoku/judgeeyes/cht/adventure/friend.html', 'official_game_system',
            '帮居民解决烦恼可结交好友、提高在地评价并开放新支线|九州一番星店主、早乙女月乃和好友电话消息',
            '好友均指本作角色。题目只问已出现的互动，不保证现实关系或特定剧情奖励。'),
    _source('CH1', 'PowerPyx 首章实玩：案件对话与附加搜查目标',
            'https://www.powerpyx.com/judgment-chapter-1-walkthrough/', 'firsthand_gameplay_reference',
            '新谷来电前可漫游|问羽村的选项和酒吧会话|KJ Art 搜查目标、附加猫与游戏无人机镜头|九州一番星外搜查|九十九手办委托',
            '筛去跟踪、进楼或攻击的具体操作。只采用共通的游戏情境、UI 目标和地点，不提供正确答案。'),
    _source('FILE', 'Game of Guides 首章游戏画面：手机案件档案',
            'https://video-game-guide-walkthrough.supersoluce.com/solution/judgment-guide-walkthrough/judgment-main-story/chapter-01-three-blind-mice/',
            'firsthand_gameplay_reference', '游戏手机档案有人物、物证、案件进度|新谷与羽村的菜单化问答|事务所沙发休息',
            '只参考实玩画面上已有的菜单项目、场景次序和叙事角色。'),
    _source('STORY', 'SEGA 官方：八神、源田、海藤角色介绍',
            'https://games.sega.com/judgment/home.html', 'official_product',
            '八神离开律师行业，在事务所与海藤搭档|源田与八神之间的照顾关系|大久保旧案和神室町新案的关系',
            '只引用剧情事实；案件与人物分析是玩家自己的解读。'),
    _source('ARCADE', 'SEGA 重制版专稿：神室町与无人机 D 联赛',
            'https://blog.playstation.com/?p=348419', 'publisher_explanation',
            '千禧塔大厅报名无人机联赛|零件与喷漆|熟悉餐馆、街机厅和海藤关系',
            'SEGA 为重制版发布的介绍。无人机仅问游戏联赛的装配和赛道体验。'),
    _source('DRONE', 'GameFAQs 实玩：D 联赛的零件和课程',
            'https://gamefaqs.gamespot.com/ps4/247615-judgment/faqs/77509/drone-racing', 'firsthand_gameplay_reference',
            '机架、马达、螺旋桨等零件会改变速度、操控或耐久|联赛与计时类玩法|可用材料和零件成本',
            '和 SEGA 重制版专稿交叉，只保留共有的联赛玩法，不用精确数值、PS4 特有输入或硬件术语。'),
    _source('OFFICE', 'Neoseeker 实玩：唱片、装饰与事务所沙发',
            'https://www.neoseeker.com/judgment-sega/walkthrough/Basics-YagamiDetectiveAgency',
            'firsthand_gameplay_reference', '八神事务所可听已取得的唱片、摆放已有装饰和在开放时休息',
            '首发资料只用重制版仍共有的生活功能。避开 PS4 弹珠台和续作主机。'),
    _source('ROOM', 'KotakGame 重制版实玩：摆设与神室町商店',
            'https://www.kotakgame.com/review/detail_review/3508/5171/Judgment-Remastered/0/2/',
            'firsthand_gameplay_reference', '重制版保留装饰八神办公室的功能|神室町含商店、餐馆及街机厅',
            '仅用于印证重制版生活设施；题内只选择已有物品或已开放入口。'),
    _source('ACH', 'Steam 本作成就：好友、猫、支线和 KamuroGo',
            'https://steamcommunity.com/achievements/2058180', 'official_achievement_list',
            '搜查中有可选的猫|KamuroGo 有商店与街区任务|好友与支线各有完成记录',
            '只核对类别；不考奖杯数量，不把完成或稀有度当性格信号。'),
    _source('CITY', 'Time 实玩：神室町居民事件与餐馆',
            'https://time.com/5633611/judgement-review/', 'firsthand_gameplay_reference',
            '街上与店员交朋友|用餐、小游戏和支线各有游戏内进度|餐馆和日常氛围',
            '只提取亲自游玩记录中的生活情境；不复述暴力段落或具体伤害操作。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        options = choices[offset:] + choices[:offset]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'source_ids': ['JUD252_' + key for key in references.split()],
            'modes': [],
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'options': [
                {'id': identifier, 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for identifier, (label, signal) in zip('ABCD', options)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按亲自玩过的情境作答。对话和搜查选项只指游戏界面，不作为现实判断。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


QUESTIONS = [
    _slot(1, '案子之外的空档', '分辨推进案件、街区探索与居民交流的优先顺序。', (
        ('等新谷电话', '还在等新谷来电。八神现在能在神室町自由走。你会先做什么？', 'CH1 FRIEND FILE', (
            ('找认识的店员，看看他上次的事有没后续', 's'),
            ('绕进一段没走过的街，看看有些什么店', 'w'),
            ('翻开案件档案，把刚问出的内容过一遍', 'quest_progress_review'),
        )),
        ('回到神室町的第一条岔路', '和羽村聊完回到神室町。任务让你去桑拿店问消息，附近还有没进过的店。你先去哪？', 'CH1 ROOM', (
            ('先去桑拿店，把案子接下去', 'stated_objective_progress'),
            ('进一家没去过的店，先看看这片街区', 'w'),
        )),
        ('去千禧塔前的时间', '你路过千禧塔，无人机 D 联赛已经能报名。当前案件也能继续。你会怎么安排？', 'ARCADE SEGA', (
            ('现在报名，先试神室町的赛道', 't'),
            ('继续案件，先看看八神要去见的人', 's'),
        )),
    )),
    _slot(2, '搜查画面先确认哪处', '区分可选发现、确认主目标与分辨画面细节。', (
        ('KJ Art 门外的搜查', 'KJ Art 外进入搜查画面。海藤还没点出来，画面里有只猫。你先确认哪一个？', 'CH1 ACH', (
            ('先确认海藤，把这段调查接下去', 'stated_objective_progress'),
            ('先点那只猫，想顺手收下这处发现', 'c'),
        )),
        ('无人机的额外发现', 'KJ Art 的无人机搜查还没结束。你看到任务要找的人，也看到一处能调查的额外目标。你先看哪边？', 'CH1 SEGA', (
            ('先确认任务目标，看看案件下一步', 'stated_objective_progress'),
            ('先看额外目标，想知道这个镜头漏没漏别的', 'w'),
        )),
        ('拉面店外的摄像头', '九州一番星外的搜查画面里，摄像头和猫都能确认。你会先点哪个？', 'CH1 ACH FRIEND', (
            ('点摄像头，接着看这条证据能说明什么', 's'),
            ('点猫，把这处容易错过的发现记下来', 'c'),
        )),
    )),
    _slot(3, '从哪条线索下手', '分辨拼接证据、理解人物和读清现成记录。', (
        ('羽村的问话菜单', '在警署问羽村时，对话菜单里同时有不在场证明和被害人。你会先从哪项问起？', 'CH1 FILE', (
            ('先问不在场证明，想弄清那晚的时间线', 'p'),
            ('先问被害人，想知道两人此前的关系', 's'),
        )),
        ('案件档案里的两栏', '新谷谈完委托后，手机案件档案可以翻了。你会先点人物，还是先看证据？', 'FILE CH1', (
            ('看人物栏，先认清谁和这起案子有关', 's'),
            ('看证据栏，先把已经知道的几件事拼起来', 'p'),
        )),
        ('馆内外两条问答', '游戏里去俱乐部询问门口录像时，还能问店里之前发生的争执。你想先聊哪一边？', 'CH1 SEGA', (
            ('从录像问起，先核对能对应的时间', 'game_reference_first'),
            ('从争执问起，先理解在场的人为什么起冲突', 's'),
        )),
    )),
    _slot(4, '接谁的委托', '分辨选择明确报酬、居民故事与探索委托来源。', (
        ('事务所委托板', '八神事务所的留言板来了新委托，源田那边的主线也能继续。你会先做哪件？', 'CASE SEGA', (
            ('读委托板，看看有没碰过的新委托', 'w'),
            ('先去源田那边，想接着追主案', 's'),
        )),
        ('沙织手上有可接的活', '你已经能在源田事务所找沙织接支线。手头的钱够用，城里也还有好几个没见过的委托。先做什么？', 'CASE FRIEND', (
            ('先接眼前这份，把这一趟的收入和 SP 拿到手', 'g'),
            ('这次先去街上看看，想碰到没见过的委托人', 'w'),
        )),
        ('Tender 老板也有委托', 'Tender 老板有新委托，八神事务所的板上也有。你今晚只想接一个，先去哪看？', 'CASE', (
            ('留在 Tender，听老板先说是什么事', 's'),
            ('回事务所看板，先挑一件自己最想查的', 'game_reference_first'),
        )),
    )),
    _slot(5, '街上碰到熟人', '比较追问人物后续、提高街区熟悉度与按当前任务行动。', (
        ('九十九托买的手办', '九十九发来消息，请八神去惠比寿屋买手办。你原本也有别的路要走。你怎么安排？', 'CH1 FRIEND', (
            ('先送手办，想看看九十九拿到的反应', 's'),
            ('记着这事，先走本来要走的主线路线', 'stated_objective_progress'),
        )),
        ('九州一番星见到店主', '你到九州一番星，店主有还没聊完的好友事件。八神现在也可以离开去办事。你会做什么？', 'FRIEND CASE', (
            ('和店主聊会儿，问问上次说的事怎么样了', 's'),
            ('这次先去办案，下次来吃面时再聊', 'stated_objective_progress'),
        )),
        ('月乃又发了消息', '早乙女月乃的好友联系已经开放，手机上有新消息。另有已接委托等着做。你先忙哪头？', 'FRIEND CASE', (
            ('先看她说了什么，接着关心她那边的事', 's'),
            ('先把接到的委托做完，空下来再回信', 'stated_objective_progress'),
        )),
    )),
    _slot(6, '无人机下一场怎么准备', '区分练熟赛道、调整配置、创作外观与追逐成绩。', (
        ('直道够快但弯里不稳', '联赛上一场直道跑得快，过弯却不稳。你有更灵活的备用零件。下一场前会怎么做？', 'ARCADE DRONE', (
            ('换更好拐弯的零件，试试这套搭配', 'b'),
            ('先不换，拿原来的配置再练这段弯', 't'),
        )),
        ('机架和喷漆', '千禧塔的无人机菜单里，新的机架和喜欢的颜色都已经有了。开赛前，你先动哪里？', 'ARCADE DRONE', (
            ('调一调机架和零件，配成这条赛道顺手的手感', 'b'),
            ('先选颜色，想让自己的机子在赛道上一眼认出来', 'a'),
        )),
        ('街机厅的时间', '今天还没去过无人机赛场。你经过 CLUB SEGA，既能打一局街机，也能去接主线。你先做哪件？', 'SEGA ARCADE', (
            ('先进街机厅，打一局自己想破分的游戏', 'k'),
            ('先走主线，想看看这次案情怎么发展', 's'),
        )),
    )),
    _slot(7, '手机上两件能做的事', '分辨清单补齐、检查状态和关注街区新动向。', (
        ('KamuroGo 两个栏目', '你就在神室町，打开 KamuroGo 能看商店任务和街区任务。今天先做哪一栏？', 'ACH CITY', (
            ('先看商店栏，把一家常去的店推进一点', 'c'),
            ('翻街区任务，看有没有没试过的活动', 'w'),
        )),
        ('店里还有一道没点过', '你正坐在神室町的常去餐馆，菜单上有爱点的菜，也有一项还没点过。今天吃什么？', 'ACH CITY ARCADE', (
            ('试一道没点过的，想把这家菜单补齐', 'c'),
            ('照旧点最熟悉的那道，就想在这儿歇会儿', 'h'),
        )),
        ('技能点够学一项', '八神手机里，手头的 SP 只够先学一项。两个已开放的技能你都想要。你会怎么选？', 'ARCADE SEGA', (
            ('先学最适合自己这轮玩法的一项，马上试试', 'b'),
            ('先看两项说明，对过用途再花 SP', 'game_reference_first'),
        )),
    )),
    _slot(8, '回事务所歇一下', '比较放松熟悉感、布置表达与案件推进。', (
        ('唱片和工作', '回到八神事务所，手里有已能播放的唱片，眼前的委托也能接着做。你先忙什么？', 'OFFICE ROOM CASE', (
            ('先放一张熟悉的唱片，在事务所待一会儿', 'h'),
            ('先去做手上的委托，想看最后的结果', 'stated_objective_progress'),
        )),
        ('书柜边有个空位', '八神事务所能布置了。你手上有已经拿到的摆件，柜子上也有地方。你会怎么安排？', 'OFFICE ROOM', (
            ('现在试摆几样，挑一个自己喜欢的样子', 'a'),
            ('先不挪摆设，出门办手边的委托', 'stated_objective_progress'),
        )),
        ('沙发休息提示', '首章回到事务所，沙发已经能用。眼下也可以翻手机看案件。你会先做哪件？', 'CH1 FILE OFFICE', (
            ('先在沙发上休息，好接着看下一天', 's'),
            ('先看一次案件档案，把今天的事理清楚', 'quest_progress_review'),
        )),
    )),
    _slot(9, '旧案怎样牵到现在', '识别对证据联系、人物动机以及角色际遇的关注。', (
        ('八神曾是律师', '回想第一次知道八神为什么不再做律师时，你最想继续弄清什么？', 'PC SEGA STORY', (
            ('大久保的旧案和眼下这一案怎么连上', 'p'),
            ('八神碰到新委托时，还怎么面对以前的决定', 'r'),
        )),
        ('源田没有放下八神', '回想见到源田和八神谈起以前的工作时，什么细节让你最想接着看？', 'SEGA STORY', (
            ('想知道源田为什么还肯把新委托交给他', 's'),
            ('想看八神离开律所后，面对熟人会怎么回应', 'r'),
        )),
        ('选择问话的先后', '回想你第一次用问话菜单时，自己通常从哪一类问题开始？', 'CH1 FILE', (
            ('从能核对时间或案情的问项开始', 'p'),
            ('先问人物之间的过节，再想发生了什么', 's'),
        )),
    )),
    _slot(10, '玩过的神室町消遣', '识别对熟悉感、自选挑战和重试反馈的不同投入。', (
        ('D 联赛失手的那一段', '回想无人机联赛有一段你没有跑顺。下一轮你实际更注意什么？', 'ARCADE DRONE', (
            ('记住那个弯的进出点，在下一圈只练这段', 't'),
            ('换掉一个零件，再看同一段手感变没变', 'f'),
        )),
        ('CLUB SEGA 投的那一局', '回想在 CLUB SEGA 打过的一局，你当时更想从那局得到什么？', 'SEGA ARCADE', (
            ('争取超过自己先前打过的分', 'k'),
            ('重温自己认得的旧机台，打到想停为止', 'h'),
        )),
        ('把熟街走一遍', '回想不赶案情的一次，你在神室町多走一段主要为了什么？', 'SEGA ROOM CITY', (
            ('看看以前路过却没进去的门面', 'w'),
            ('再回到自己常去的街口和店门前', 'h'),
        )),
    )),
    _slot(11, '自己会记住哪份人情', '区分角色互动、案情推动和街区熟悉度。', (
        ('和海藤搭档的那次', '回想八神和海藤在事务所接上同一件事时。你那时更想留意什么？', 'STORY ARCADE CH1', (
            ('他们不用说全也知道对方打算做什么的样子', 's'),
            ('两人刚凑到一起，案子多出来哪条线索', 'p'),
        )),
        ('在地评价升上去', '回想第一次发现交朋友会带来新的委托。你当时优先做了什么？', 'FRIEND CASE ACH', (
            ('回到常去的店，把和熟人没聊完的事接上', 'h'),
            ('去看新委托，想再办一件与主线无关的案子', 'optional_objective'),
        )),
        ('第一次给九十九送手办', '回想第一次给九十九送手办时，你为什么愿意跑这一趟？', 'CH1 FRIEND', (
            ('想看看九十九除了查东西还对什么感兴趣', 's'),
            ('想把手上的这项小委托做完', 'stated_objective_progress'),
        )),
    )),
    _slot(12, '细节值得再看一眼', '分辨寻找漏掉要素、看场景及把证据串起来。', (
        ('案件档案出现更新', '回想你见到手机档案有更新提示的那次。你当时翻开它最想看什么？', 'FILE ACH', (
            ('新加了哪条证据，能不能和前面那件事对上', 'p'),
            ('看看哪一栏刚更新，想把已有记录都翻过一遍', 'c'),
        )),
        ('搜查画面里的猫', '回想一次你看到搜查画面里不属于主目标的猫。你为什么会特地注意它？', 'CH1 ACH', (
            ('想补上当时还没找到的搜查彩蛋', 'c'),
            ('想看紧张的案情里，这只猫被放在什么位置', 'a'),
        )),
        ('事务所用过的摆设', '回想你在八神事务所里看过自己用过的摆设或唱片。你主要想留下什么感觉？', 'OFFICE ROOM', (
            ('挑几件摆在一起，让事务所像自己布置过的', 'a'),
            ('留住最熟悉的摆设和唱片，回来时跟上次一样', 'h'),
        )),
    )),
]


PACKS = [pack(
    'judgmentpc252', '审判之眼：死神的遗言 Remastered', ['steam-2058180'],
    'Steam 初代重制版：神室町调查、好友事件、街区活动', QUESTIONS,
    notes=(
        '该题包对应 2022 年上线的 Steam Windows 初代 Remastered。',
        '无人机、支线或后段情境未体验时可换题。问话只涉及游戏内选单和叙事取舍。',
    ),
)]
PACKS[0]['author_review'] = 'source_checked_and_editorially_revised'
