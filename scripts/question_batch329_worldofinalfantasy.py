"""World of Final Fantasy (Steam Windows standard edition, 552700)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('WF329_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 中文商店：World of Final Fantasy 标准版',
            'https://store.steampowered.com/app/552700/WORLD_OF_FINAL_FANTASY/?l=schinese',
            'official_product', '2017 Windows 本体、莲恩和朗恩、格利摩尔、叠放和迷影兽',
            '只采用标准版本体。'),
    _source('CN', '《最终幻想：世界》中文正式版开场实玩',
            'https://www.3dmgame.com/gl/3702506_6.html',
            'firsthand_gameplay_reference', '小玉、九树丘陵、长身和迷你形态、陆行鸟宝宝等简中名称',
            '用实玩译法取得上下文，不采用版本下载内容。'),
    _source('LOC', '标准版中文实玩：科内利亚、纱拉与心灵任务',
            'https://www.gamersky.com/handbook/201711/982571_8.shtml',
            'firsthand_gameplay_reference', '科内利亚、纱拉公主、雪拉菲和竞技场名称',
            '与 Steam 本体流程交叉核对。'),
    _source('RUN', '2017 PC 首发版本完整实玩系列',
            'https://www.youtube.com/watch?v=63pxkQveiUU',
            'firsthand_gameplay_reference', 'Windows 原版引导、城镇、迷影兽与两位主角',
            '2017 实录，不依赖后来的 Maxima 扩展。'),
    _source('START', '标准版初期图文实玩：泉水森林和迷影板',
            'https://primagames.com/eguides/world-of-final-fantasy-eguide/main-story-walkthrough/chapter-1-land-of-the-lilikin',
            'firsthand_gameplay_reference', '变大变小、首只迷影兽可起名、迷影板、探索同伴和寄存',
            '只使用本体动作，忽略主机按键。'),
    _source('STACK', '标准版实玩手册：叠放、能力与战斗节奏',
            'https://primagames.com/eguides/world-of-final-fantasy-eguide/the-mechanics-of-grymoire/battle-mechanics',
            'firsthand_gameplay_reference', '两位主角各有两套叠放、主动/等待模式、不同组合的能力',
            '战斗仅用菜单与虚构取舍。'),
    _source('FIELD', '标准版地图实玩：跨越、重量要求和返回据点',
            'https://primagames.com/eguides/world-of-final-fantasy-eguide/the-mechanics-of-grymoire/adventure-mechanics',
            'firsthand_gameplay_reference', '地图支援技能、秘密区域、传送门、寄存服务',
            '仅描述游戏画面中的虚构功能。'),
    _source('TEA', '标准版支线实玩：忘名少女的茶室',
            'https://primagames.com/eguides/world-of-final-fantasy-eguide/miniventures-the-coliseum/intervention-quests-at-the-girls-tearoom',
            'firsthand_gameplay_reference', '茶室、守护者徽章、干涉任务与可分配的宝石',
            '不使用 Maxima 添加的守护者或支线。'),
    _source('MID', '本体第五章和小任务实玩',
            'https://primagames.com/eguides/world-of-final-fantasy-eguide/main-story-walkthrough/chapter-5-the-champion-who-saved-grymoire',
            'firsthand_gameplay_reference', '火光森林藤蔓、传送门、光之战士和早期茶室',
            '仅用已可遇到的场景。'),
    _source('ICE', '本体第六章冰域实玩',
            'https://primagames.com/eguides/world-of-final-fantasy-eguide/main-story-walkthrough/chapter-6-solace-from-the-ice',
            'firsthand_gameplay_reference', '冰域旅馆、秘密区域和两种探索技能',
            '使用虚构地形和迷影兽探索。'),
    _source('ORIG', '2016 标准版全章节实玩',
            'https://gamefaqs.gamespot.com/ps4/168651-world-of-final-fantasy/faqs/74241',
            'firsthand_gameplay_reference', '竞技场、九树丘陵、变体、人物故事和本体结束后流程',
            '经过标准版 2017 PC 实玩确认或基础数据交叉验证。'),
    _source('BOARD', 'Steam 首发后本体玩家：迷影板变体',
            'https://steamcommunity.com/app/552700/discussions/0/1729828401684457662/',
            'firsthand_gameplay_reference', '迷影板能查看能力，体型变体有各自节点及共享能力',
            '本讨论早于 Maxima 发行。'),
    _source('ACH', 'Steam 本体手册和收集成就',
            'https://steamcommunity.com/achievements/552700',
            'official_product', '迷影板、拟态图鉴、竞技场、干涉任务和两个形态的进度',
            '以本体原有成就为准。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, prompt, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['WF329_' + key for key in references.split()], 'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam 标准版实际玩过的地方作答。没体验过可以换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'worldofinalfantasypc329', '最终幻想：世界', ['steam-552700'],
    'Square Enix 2017 年的 Steam Windows 标准版 World of Final Fantasy。',
    [
        _slot(1, '刚加入的迷影兽怎么处置', '比较起名、跟随用途与收进队伍的兴趣。', [
            ('第一只陆行鸟宝宝起名框', '起始森林收进第一只陆行鸟宝宝，马上能给它起名。你会现想一个，还是沿用默认名？', 'PC CN START RUN',
             [('现想个名，后面一起走更容易认出它', 'r'), ('用默认名，想先看看它能跟到哪', 'g')]),
            ('队里满了而一只新迷影兽进箱', '迷影兽携带位满了，新收到的一只先去了寄存箱。你会回传送门换它出来吗？', 'START FIELD ORIG',
             [('回去换，我想马上和它一起走一段', 'i'), ('先留箱里，这段先按原队走完', 't')]),
            ('陆行鸟宝宝能学场地能力和其他节点', '陆行鸟宝宝的迷影板已经有点数。你会先学能跟在队旁的能力，还是点想用的其他能力？', 'START STACK',
             [('学跟随，想看看它会在路边找到什么', 'w'), ('点别的能力，想先把队里这块配好', 'b')]),
        ]),
        _slot(2, '变大变小以后怎么叠', '区分构筑、外观与固定搭配。', [
            ('观察小玉与主角长身态和迷你态', '刚能变成长身和迷你形态。你会试着在不同高度放同伴，还是选一个顺眼的形态一直用？', 'START CN STACK',
             [('两个形态都配，想看看不同同伴能站在哪层', 'b'), ('用喜欢的形态，想看队伍一直用这个样子', 'a')]),
            ('莲恩与朗恩分别更换一套', '堆叠设置里莲恩和朗恩各有两套。你想先给眼下形态配好，还是顺便把另一个形态也排一遍？', 'START STACK RUN',
             [('先弄好正在用的一套，手感熟了再调另一套', 't'), ('另一套也配好，走一半想变形就换', 'y')]),
            ('新体型迷影兽能放进空组合', '迷影兽刚解锁一种体型变化。你会改现在的叠放去试这个体型，还是留住以前那一套？', 'BOARD STACK ORIG',
             [('换一下，想试试看多一种体型能配出什么', 'b'), ('照旧配，先把这段路用熟悉的方式走掉', 't')]),
        ]),
        _slot(3, '传送门近在眼前', '观察主动探索、保持目标与临时调整同伴。', [
            ('起始森林第一处黑暗裂缝', '起始森林第一次遇到黑暗裂缝。你会现在踏进去看，还是先在附近多找点迷影兽？', 'START ORIG FIELD CN',
             [('进去看一眼，想知道裂缝里是什么', 'w'), ('先在附近多找几只，凑好队伍再进', 'y')]),
            ('冰锥区域路线与秘密分岔', '冰锥区域遇到能用迷影兽打开的岔口。已经带了合适的同伴，你会先进去看看吗？', 'ICE FIELD',
             [('进去看，想知道冰壁另一侧藏了什么', 'w'), ('先走原路，想把当前章节接上', 'g')]),
            ('出发前在门旁检查寄存箱', '传送门边能调出寄存的迷影兽。你会先找只会场地技能的小伙伴，还是带现在这一队出发？', 'START FIELD RUN',
             [('先换上有新技能的，路上遇到岔口好试', 'b'), ('先用现有队伍，实际走到那里再考虑', 't')]),
        ]),
        _slot(4, '小路上要停多久', '辨别道具条件、探索好奇与顺路进行。', [
            ('拦路魔像想收指定东西', '迷宫里有个魔像挡路，要你拿指定东西来。你会先在它附近找，还是先看没走过的岔路？', 'FIELD ORIG',
             [('在附近找，想把这个小谜题先解开', 'p'), ('先逛岔路，也许能顺路看见更多东西', 'w')]),
            ('灯火之森藤蔓后方的小区域', '灯火之森有藤蔓挡住旁边一条路。已经带了会开路的迷影兽，你会先去那边吗？', 'MID FIELD',
             [('去，想看看主路以外是什么', 'w'), ('沿主路先找本章的人物，回来再试', 's')]),
            ('科内利亚回到城门和小任务', '科内利亚的门开着，也还能在城里接小委托。你会留一阵做委托，还是先去看主线下一站？', 'ORIG FIELD TEA LOC',
             [('留在城里，想把这几个具体的小事结了', 'q'), ('走主线，看看传送门能带到哪里', 'g')]),
        ]),
        _slot(5, '板上的点数先给哪个想法', '观察长期培养、即时试用和图鉴兴趣。', [
            ('新迷影板上两个都够点的节点', '迷影板上眼下点数只够一个。你会先拿马上能用的能力，还是沿着更想要的变体攒下去？', 'START BOARD',
             [('先拿马上能用的，这趟就可以试', 'i'), ('先存起来，我更想开出那种变体', 'g')]),
            ('迷影板开放能力列表核对', '一只迷影兽已经能变体。你会先打开能力列表对照，还是直接用新外形跑一段？', 'BOARD STACK',
             [('看完列表再变，想知道哪些能力还可用', 'y'), ('直接变，想先看看跟在队伍里的样子', 'a')]),
            ('第一张迷影板要全点亮或开始培养第二只', '第一张迷影板还差几格，另一只迷影兽也想培养。你下一趟先带哪一只？', 'ACH START BOARD',
             [('继续带头一只，想把这张板点齐', 'c'), ('换另一只，想先学不同的能力', 'g')]),
        ]),
        _slot(6, '挑战条件给不给收藏留时间', '区分按图鉴追目标、试新活动和继续所在章节。', [
            ('竞技场找到主线曾错过的迷影兽', '竞技场刚开放一项挑战，里头有路上错过的迷影兽。你会现在进去试收，还是先回主线？', 'ORIG FIELD ACH',
             [('先试竞技场，想把错过的那只补进来', 'c'), ('继续主线，遇到下一种再收也行', 's')]),
            ('同一区域出现已收和未收的迷影兽', '在林里又遇到新的迷影兽，手边正有它的道具。你会先看这次的收服条件，还是把这回合先打完？', 'START FIELD RUN',
             [('翻条件，看看这次能不能请它加入', 'c'), ('照原来节奏过这一场，后面还能再遇到', 't')]),
            ('等待与主动设置已可选', '要重新练一套叠放，你会切到等待模式慢慢挑指令，还是留着主动模式试手？', 'STACK PC',
             [('切等待，想把几条新指令都看清', 'y'), ('留主动，想看这套用起来够不够顺', 't')]),
        ]),
        _slot(7, '茶室的宝石花在哪里', '观察剧情补充、熟人登场和计划留存。', [
            ('第五章茶室首次可花宝石', '忘名少女的茶室刚开，宝石够换徽章，也够接一个干涉任务。你先把它用在哪？', 'TEA MID ORIG',
             [('换光之战士的徽章，想把熟悉的人带进队伍里看看', 'r'), ('接干涉任务，想先看当事人自己的故事', 's')]),
            ('茶室看到拯救纱拉公主的心灵任务', '茶室解锁了纱拉公主的支线。你会先进去看这段故事，还是留宝石等更想看的任务？', 'TEA MID LOC',
             [('先进去，想看看她那边发生了什么', 's'), ('留宝石，等更惦记的人物支线开放', 'y')]),
            ('已能回茶室但仍可从门出发', '九树丘陵一头能去茶室，一头能回格利摩尔。你会先查今天新开的委托，还是直接回当前章节？', 'TEA FIELD RUN',
             [('去茶室，想先知道又多了谁的故事', 's'), ('先回格利摩尔，想把眼前章节接着玩', 'g')]),
        ]),
        _slot(8, '两个人和小伙伴怎么带出门', '比较角色外观、适应地形与收集便利。', [
            ('有两个形态后回城变小再进街', '回到有小人居民的城镇，你会让姐弟换成迷你形态一起走，还是保留他们原来的样子？', 'CN START FIELD',
             [('变小，想和街上的人站在同一个尺度', 'a'), ('保留原样，已经很习惯两人的这个造型', 'r')]),
            ('雪拉菲能帮整理闲置迷影兽', '雪拉菲能打开迷影兽寄存箱。你会先翻一下还有哪些没带过，还是赶着下一个门出去？', 'START ORIG FIELD CN LOC',
             [('翻一下，看看哪只一直收着没用过', 'c'), ('先走，想把正在进行的路线走到底', 'q')]),
            ('冰域出发时考虑能飞越或打通地形', '从冰域的传送门出发，能换上会飞越间隔的，也能换会打开障碍的。你先带哪类？', 'ICE FIELD',
             [('带会飞越的，想去看看隔着空处的那边', 'w'), ('带能打开障碍的，想探一探那些被挡的岔口', 'p')]),
        ]),
        _slot(9, '故事开头记住的那张脸', '区分人物感受、关系和梦一样的场景。', [
            ('九树丘陵姐弟对话和彼此关系', '九树丘陵刚醒来那段，你先记住莲恩和朗恩怎么说话，还是这个镇怎么显得那么空？', 'PC RUN CN',
             [('那两个一开口就知道是一起长大的', 'r'), ('更记得这个看着平常、却空荡的镇', 'a')]),
            ('小玉解释遗忘的过去', '小玉提到姐弟忘了很多旧事时，你更惦记小玉怎么知道，还是更想看两人找回记忆后的样子？', 'PC CN START RUN',
             [('更想知道它为什么对他们这么熟悉', 'p'), ('想看他们知道过去以后会怎么面对', 'r')]),
            ('在科内利亚见到熟悉守护者', '科内利亚遇到光之战士时，你更记得熟悉面孔回来，还是好奇他和这个世界的关系？', 'MID ORIG PC',
             [('看见他出场就想到小时候玩过的故事', 'r'), ('更想知道格利摩尔会怎样安排他的来历', 's')]),
        ]),
        _slot(10, '哪一种地形最有意思', '比较对环境、找路与场地功能的记忆。', [
            ('森林陆行鸟宝宝跟在附近', '陆行鸟宝宝第一次跟着你在林里找东西，你更记得小家伙跑来跑去，还是路边原来有东西可找？', 'START RUN CN',
             [('更记得它那么小还很忙的样子', 'r'), ('一路走还有发现，比直奔目标有意思', 'w')]),
            ('冰域从旅馆出来再入冰路', '走完冰域这一段，你更记得旅馆一出来的冷调画面，还是发现好些冰路交错在一起？', 'ICE FIELD',
             [('想到的是外面一片冰色，和旅馆里差很多', 'a'), ('最记得一路摸清还有哪条路可去', 'w')]),
            ('用门重新回到九树丘陵', '用门回到九树丘陵时，你更喜欢熟悉的镇能歇一歇，还是想到下次过门又会去新地方？', 'FIELD START RUN',
             [('回熟悉的镇可以把刚才的事放一放', 'h'), ('一想到下一道门就忍不住好奇另一边', 'w')]),
        ]),
        _slot(11, '记录变多后留下什么', '区分补名录、偏心某只伙伴和解锁反馈。', [
            ('图鉴第一次出现自己刚收的伙伴', '迷影兽图鉴第一次多了一条自己刚收的记录，你更在意空格填上了，还是有它陪着继续走？', 'START ACH',
             [('那一空填上时很满足', 'c'), ('更想看刚收的伙伴接下来能做什么', 'r')]),
            ('同一种迷影兽的多个体型', '同一种迷影兽的几种形态都玩过后，你更记得外形的变化，还是体型不同让叠放出现新组合？', 'BOARD STACK',
             [('更记得换一次外形就像看到新同伴', 'a'), ('更喜欢试它和谁能摆在一套里', 'b')]),
            ('竞技场的图鉴与完成标记', '在竞技场里补到路上错过的迷影兽时，你更看重收到了，还是终于把那场挑战打过了？', 'ORIG ACH',
             [('多了一条日后能查的记录更开心', 'c'), ('那场打过时才真的有成就感', 'k')]),
        ]),
        _slot(12, '重回某一页的理由', '区分故事补全、调阵与回味旧场景。', [
            ('叠放终于出现一组想要的搭配', '回想第一次叠出自己喜欢的一塔，你更爱它的造型，还是三个角色各有一件正好能做的事？', 'PC STACK RUN',
             [('一眼看上去就是自己最喜欢的那一队', 'a'), ('放在一起才发现几种能力真能搭上', 'b')]),
            ('支线从他人角度看原主线的事情', '从茶室完成第一次干涉以后，你更喜欢补上没看到的角度，还是愿意再帮几个熟悉的人？', 'TEA MID',
             [('多一面故事，有些原来想不通的就明白了', 's'), ('想到认识的人也有自己的难处，愿意多帮一把', 'r')]),
            ('外出回到熟悉的丘陵公园', '再回九树丘陵的公园，你记得更牢的是小玉和姐弟说的话，还是它每次带你回到熟地方的感觉？', 'START CN RUN',
             [('喜欢小玉说话的样子和他们几个人的相处', 'r'), ('从奇怪的地方绕回来，见到熟景就放松了', 'h')]),
        ]),
    ],
)]
