"""LEGO Marvel Super Heroes 2 (Steam PC sequel, 647830)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('LM318_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 商店：LEGO Marvel Super Heroes 2',
            'https://store.steampowered.com/app/647830/LEGO_Marvel_Super_Heroes_2/?l=schinese', 'official_product',
            '2017 年 TT Games PC 正篇|Windows|简中商店文案和玩家评测|本地合作', '续作本体，不含季票。'),
    _source('ZH', 'Steam 繁中正式介绍：LEGO 漫威超級英雄 2',
            'https://store.steampowered.com/app/647830/LEGO_Marvel_Super_Heroes_2/?l=tchinese', 'official_product',
            '原作中文名、时间之城、征服者康、正式繁中界面', '题干用易识别的简体中文。'),
    _source('LEGO', '乐高官方：Chronopolis 与时代变体英雄',
            'https://www.lego.com/en-lt/themes/marvel/games/marvel-super-heroes-2', 'official_product',
            '克罗诺波利斯、时代混搭、角色能力与多人小游戏', '以本作 2017 原版玩法为准。'),
    _source('MANUAL', 'Feral Steam 官方手册：切换、自由游玩、地图和收藏',
            'https://www.feralinteractive.com/en/manuals/legomarvelsuperheroes2/latest/steam/', 'official_manual',
            '已解锁英雄的角色选择|粉砖、金砖、小套件、斯坦·李与格温侍|世界探索和同屏',
            '只取 Windows 和 macOS 共用能力及菜单。'),
    _source('ROUTE', 'Steam PC 玩家原创实玩记录：本体各关与开放城区',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=1201250374', 'firsthand_gameplay_reference',
            '剧情和自由模式差异、各城区真实谜题、角色自制需求、问答、收集',
            '仅取 DLC 段落之前的正篇内容。'),
    _source('MENU', 'Windows 实玩记录：关卡选择和自定义入口',
            'https://gamefaqs.gamespot.com/pc/209994-lego-marvel-super-heroes-2/faqs/75416/menus', 'firsthand_gameplay_reference',
            '剧情关可重玩、自由游玩、暂停角色卡片及大宅自定义入口', '只使用本作电脑功能。'),
    _source('MANSION', '复仇者大宅和角色创作者的实录',
            'https://www.youtube.com/watch?v=FA6CK6CWYMk', 'firsthand_gameplay_reference',
            '大宅布局、格温侍房间、自订头部/身体/能力', '大宅与前作神盾局飞船入口区分。'),
    _source('XANDAR', 'Xandar、城镇服务与特殊能力的同版实玩',
            'https://www.trueachievements.com/game/LEGO-Marvel-Super-Heroes-2/walkthrough/13', 'firsthand_gameplay_reference',
            '山达尔自制角色委托、广场、六边形谜题、自由城区',
            '采取本体共有情境，不采用其他平台操作。'),
    _source('GWEN', '格温侍额外关与自由模式逐关实玩',
            'https://www.trueachievements.com/game/LEGO-Marvel-Super-Heroes-2/walkthrough/20', 'firsthand_gameplay_reference',
            '本体格温侍独立小关、重玩和粉砖奖励', '格温侍本体支线不等同于商店 DLC。'),
    _source('MEDIEVAL', '中世纪城区的谜题、角色和竞速实录',
            'https://www.youtube.com/watch?v=ymsSOFANvfU', 'firsthand_gameplay_reference',
            '城堡、金砖纪念碑、船赛、赛道、梅林收集与角色',
            '只使用实录开放的可选内容。'),
    _source('FREE', '本体关卡自由模式实玩一',
            'https://www.trueachievements.com/game/LEGO-Marvel-Super-Heroes-2/walkthrough/21', 'firsthand_gameplay_reference',
            '重打本体关的自由游玩|角色卡片、小套件和解救斯坦·李',
            '题中所用能力以角色已解锁为前提。'),
    _source('DLC', 'Steam 官方对本体与扩展的商品区分',
            'https://store.steampowered.com/dlc/647830/?l=schinese', 'official_product',
            '独立扩展关与本体图区别', '问卷仅使用本体区域或本体角色。'),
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
            'source_ids': ['LM318_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam 续作本体玩过的关卡和已解锁的角色作答。没体验过可以换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'legomarvelsuperheroes2pc318', '乐高漫威超级英雄2', ['steam-647830'],
    'TT Games 的 LEGO Marvel Super Heroes 2，2017 年 Steam Windows 本体。',
    [
        _slot(1, '进了时间之城先往哪去', '观察读地图、找新路或先做现成目标。', [
            ('克罗诺波利斯相邻年代', '地图已打开古埃及和西部小镇。这趟离开大宅，你会给自己挑哪一站？', 'PC ZH LEGO MANUAL',
             [('去古埃及看看金字塔在地图上怎么接', 'w'), ('到西部小镇看看有什么支线能接', 'g')]),
            ('瓦坎达黑豹像边的地图点', '在本体瓦坎达走到黑豹像旁，地图点就在眼前。你会先开地图点，还是继续逛？', 'ROUTE PC DLC',
             [('先开地图点，看附近剩哪些事', 'y'), ('先逛宫殿周边，看到什么再做', 'w')]),
            ('山达尔开场广场的两处', '山达尔广场上，外形像足球的建筑和喷泉都能到。你想先去哪儿？', 'ROUTE XANDAR LEGO',
             [('进足球形建筑，看藏了什么', 'w'), ('贴着喷泉找广场上的小机关', 'p')]),
        ]),
        _slot(2, '路边任务先帮哪一边', '比较跟随人物、收集物件和按地图推进。', [
            ('山达尔的曼蒂斯和新星至尊', '在山达尔，曼蒂斯找人聊天，新星至尊缺食物。两个任务都开着时，你先接哪一个？', 'ROUTE XANDAR',
             [('先帮曼蒂斯找人，想听听他们怎么说', 'r'), ('先帮新星至尊把食物找齐', 'c')]),
            ('开放城区的瓦坎达披萨', '瓦坎达遇到要披萨样品的阿美莉卡。你现在去找，还是先把这一区转一圈？', 'ROUTE MANUAL DLC',
             [('接下来就去收样品', 'c'), ('先逛一遍，过会儿再回她这边', 'w')]),
            ('西部镇的两种骑马任务', '西部小镇既能找走散的马，也有人邀请你赛一场。你先做哪个？', 'ROUTE LEGO',
             [('先把走散的马送回去', 'r'), ('去跟幽灵骑手赛一场', 't')]),
        ]),
        _slot(3, '玩机关时先看哪块', '区分读规则、试互动和利用已经会的角色能力。', [
            ('奇异博士的书架时钟', '圣所书架能用奇异博士转时间。第一次看到它变回来，你想接着试，还是先看看高处？', 'ROUTE LEGO',
             [('再试一下，看看另一个时间点和现在差在哪', 't'), ('先走原本上不去的梯子，看看高处', 'w')]),
            ('古埃及金字塔内的镜面', '金字塔里有几面镜子和光束。你先转一面看变化，还是先看光最后要去哪里？', 'ROUTE LEGO',
             [('先动一面，看看它会照到哪儿', 't'), ('先把发光点和要照的位置认清', 'p')]),
            ('2099实验室配对图案', '2099实验室要照面板的图样踩地板。你先翻几张看一遍，还是显示一张就去试？', 'ROUTE ZH',
             [('先翻一遍，看看有哪几种图样', 't'), ('看到一张，就去踩出对应的图样', 'p')]),
        ]),
        _slot(4, '找金砖时先做哪种小事', '观察规则解谜、帮人物与跑分练习的偏好。', [
            ('曼哈顿街头的两件事', '复仇者大宅附近有街头小剧场，也有大宅屋顶的竞速。你先去哪儿？', 'ROUTE MANSION',
             [('去帮小剧场开演，看看到底演什么', 'r'), ('到屋顶，先试试竞速能跑成怎样', 't')]),
            ('山达尔足球发球和六边形', '山达尔有发球机关和六边形小游戏。你会把下一块金砖留给哪个？', 'ROUTE XANDAR',
             [('先看看怎么用积木把发球装置拼好', 'b'), ('先多玩几次六边形小游戏', 't')]),
            ('中古城堡周围的选择', '中世纪城堡周边的竞速和帮梅林找石头都开了。你先挑哪件？', 'MEDIEVAL ROUTE',
             [('先开竞速，试试自己熟不熟这段', 't'), ('去找梅林的石头，顺便走地图上的小路', 'c')]),
        ]),
        _slot(5, '自制英雄先改什么', '区分造型、能力设计和为现有委托调整角色。', [
            ('大宅自制角色的能力和外形', '第一次到大宅自制角色，你会先看能装什么超能力，还是先挑头和衣服？', 'MANSION MENU LEGO',
             [('先配能力，想做一个自己用得顺的角色', 'b'), ('先定外形，想做出看得顺眼的造型', 'a')]),
            ('曼哈顿神力人要看泰迪熊', '神力人还在等泰迪熊装扮。进自制角色房间后，你会先做任务衣服吗？', 'ROUTE MANSION MENU',
             [('先把泰迪熊头和衣服配出来，回去交任务', 'g'), ('先给自己常用的角色换个好玩的造型', 'a')]),
            ('山达尔的星云想见机器人妹妹', '星云请你做一个机器人妹妹。头和身体已经配好，你会再调别的地方吗？', 'XANDAR ROUTE MANSION',
             [('再看看还能搭出什么有趣的样子', 'i'), ('先带去见星云，把答应的事办了', 'r')]),
        ]),
        _slot(6, '重玩一关时用哪套角色', '比较重演剧情、带便利能力与补收集。', [
            ('开场山达尔关重选模式', '山达尔开场关已经通过。下回进关卡列表，你会选剧情还是自由游玩？', 'ROUTE MENU FREE',
             [('选剧情，看银河护卫队按原来的安排出场', 's'), ('选自由游玩，换角色找之前漏的东西', 'c')]),
            ('旧西部酒馆主线和角色切换', '重玩西部酒馆关时，你会用原队伍再走一遍，还是进自由游玩换别的英雄？', 'MENU FREE ROUTE',
             [('用原队伍，想再看这帮人被凑到一起', 'r'), ('自由游玩换一个平时少用的角色', 'i')]),
            ('回中世纪城堡带什么能力', '在自由游玩重进城堡关，两种英雄都已解锁。你会先换能飞的，还是先换会传送的？', 'MANUAL ROUTE FREE',
             [('换能飞的，先看看城堡上层有什么', 'w'), ('先用能传送的，找剧情里没走的面板', 'p')]),
        ]),
        _slot(7, '攒下积木粒怎么花', '观察便利功能、收角色和保留选择余地。', [
            ('格温侍房间初试粉砖', '到复仇者大宅的格温侍房间，你会先买积木粒倍数粉砖，还是把钱留给新英雄？', 'MANSION MANUAL ROUTE',
             [('先买倍数，以后攒起来快些', 'y'), ('给新英雄留着，想先试他们的能力', 'i')]),
            ('格温侍关见到粉砖和人物卡', '自由游玩格温侍的泳池关，粉砖、人物卡都还没拿。你先去找哪一样？', 'GWEN ROUTE MANUAL',
             [('先找粉砖，想解锁派对模式', 'i'), ('先找人物卡，想把这一个角色收了', 'c')]),
            ('格温侍去漫展前的任务板', '格温侍的漫展关已经开了。你想现在去看看，还是回克罗诺波利斯补主线？', 'GWEN MENU ROUTE',
             [('先去玩一关漫展的小故事', 'i'), ('先跟着主线走，这关以后再看', 'g')]),
        ]),
        _slot(8, '同屏时如何一块儿玩', '观察分工、一起探索和对比熟悉路线。', [
            ('同屏在复仇者大宅找零件', '你和朋友在复仇者大宅帮钢铁侠找零件。你想一起走，还是各看一间屋？', 'MANUAL ROUTE MANSION',
             [('一起找，碰到东西可以马上讲给对方', 'o'), ('一人一边，先把屋子都看过', 'y')]),
            ('同屏在昆仑拼镜台', '同屏玩到昆仑的两面镜子，你愿意先站远帮看光路，还是去转自己那边的镜子？', 'MANUAL ROUTE',
             [('我先看整段光路，等下告诉搭档', 'o'), ('去动一面镜子，先看看发生什么', 't')]),
            ('单人重进克里研究所', '单人重玩哈拉研究所，看见配色的能源槽。你想按记忆来，还是先核对屏幕上的颜色？', 'ROUTE MENU',
             [('想按记忆试一把，看看还记不记得', 't'), ('先看一遍颜色，再把对应的放进去', 'p')]),
        ]),
        _slot(9, '谁在这场冒险里特别有意思', '分辨角色关系、年代差异和场景感受。', [
            ('两个时代的蜘蛛侠', '看到黑色蜘蛛侠和2099蜘蛛侠都出现，哪一种印象最深？', 'LEGO PC ROUTE',
             [('黑色蜘蛛侠，和老城的样子很搭', 'a'), ('2099蜘蛛侠，想看以后的人怎么当英雄', 's')]),
            ('先见大宅或银河护卫队', '打完山达尔开场转到复仇者大宅，你更记得银河护卫队，还是第一次走进大宅？', 'ROUTE ZH MANSION',
             [('更记得银河护卫队几个人扎堆出场', 'r'), ('更记得大宅每个房间是什么样', 'a')]),
            ('瓦坎达故事的临时搭档', '想起瓦坎达矿场，你更记得黑豹和几位临时搭档，还是矿车开到新地方？', 'ROUTE PC DLC',
             [('记得黑豹、惊奇女士和队伍的搭配', 'r'), ('记得矿车和会动的积木轨道', 'b')]),
        ]),
        _slot(10, '最想多逛的场景', '区分艺术印象、路线连接和特别的开放世界互动。', [
            ('古埃及和西部的小镇', '想起时间之城，你先想到古埃及的金字塔，还是西部小镇？', 'LEGO ZH ROUTE',
             [('想到一眼就能认出的金字塔轮廓', 'a'), ('想到在小镇里能骑着马四处逛', 'w')]),
            ('中世纪城区的城堡和水边', '中世纪城区逛完后，你更想再看城堡轮廓，还是回水上重跑一次船赛？', 'MEDIEVAL LEGO ROUTE',
             [('想停在外面，多看看城堡的样子', 'a'), ('想从水上再跑一轮，试试更快完成', 't')]),
            ('未来纽约的名单与立体街道', '回想2099纽约，你更记得街道有好几层，还是在实验室第一次用到角色的能力？', 'LEGO ZH ROUTE',
             [('记得那座城市上下能走的地方', 'w'), ('记得第一次对上实验室的积木机关', 't')]),
        ]),
        _slot(11, '最想跟别人聊的一段', '区分玩笑、人物和拼搭中的记忆。', [
            ('西部酒馆给乐队配齐东西', '西部酒馆里的乐队总算弹起来时，你更记得拼乐器，还是玩出音乐来的那一刻？', 'ROUTE LEGO',
             [('更记得把零件拼成一堆乐器', 'b'), ('更记得整个酒馆突然有了音乐', 'a')]),
            ('山达尔的奇怪访谈', '帮电击脸在山达尔打听名字时，你最爱听路人的说法，还是最后给他的建议？', 'ROUTE XANDAR',
             [('喜欢各个人嘴里说出来的答案', 'r'), ('喜欢这个委托最后提到萨卡博物馆的笑话', 'i')]),
            ('帮街头小剧场演出', '曼哈顿那场街头小戏，你更记得自己拼好机关，还是坐下来终于看到演出？', 'ROUTE MANSION',
             [('记得搭出能让演出开始的装置', 'b'), ('记得能坐下来看剧以后发生了什么', 's')]),
        ]),
        _slot(12, '通关后什么最值得回去', '分辨故事回味、用新角色发掘和地图完成感。', [
            ('回去补斯坦或看以前的过场', '故事通关后，回到关卡菜单，你更想重看喜欢的剧情，还是用新角色补斯坦·李？', 'PC MANUAL MENU FREE',
             [('重玩一关剧情，想再看原来的英雄组合', 's'), ('换角色回自由游玩，补上漏掉的斯坦·李', 'c')]),
            ('回看额外小关和粉砖格', '回玩格温侍的小关，你更在意看到角色搞笑，还是粉砖格上填完那些空位？', 'GWEN ROUTE MANUAL',
             [('想重看每关的玩笑和临时搭档', 'i'), ('想把本体小关的粉砖补整齐', 'c')]),
            ('大地图全亮之后重访', '时间之城的地图站开过以后，你更享受所有地标都认得，还是还有一处能绕进去？', 'LEGO MANUAL ROUTE',
             [('享受看大地图就知道每座城在哪', 'y'), ('喜欢在看过的城区里再发现一条支路', 'w')]),
        ]),
    ],
)]
