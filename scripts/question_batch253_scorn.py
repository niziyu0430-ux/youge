"""Scorn (Steam 698670): environmental observation and puzzle decisions."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {
        **source('SCORN253_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source('STEAM', 'Steam 简中页：Scorn 本体与 Windows 平台',
            'https://store.steampowered.com/app/698670/Scorn/?l=schinese', 'official_product',
            'App 698670、Ebb Software、Kepler Interactive、Windows 单人本体|互通地点、解谜与环境叙事',
            'Scorn 是商店正式名，蔑视为中文常称。数字画册、原声 DLC 不作为答题前提。'),
    _source('DESIGN', 'Ebb Software 在 Steam 发布的关卡设计访谈',
            'https://store.steampowered.com/news/posts/?appgroupname=Scorn&appids=698670&enddate=1669140688&feed=steam_community_announcements',
            'developer_explanation', '建筑、光线与构图引导玩家|在互连的区域推断装置作用|谜题本身承担叙事',
            '把层次、光线等作为已见体验，不凭访谈添出任意支路、任务提示或游戏档案。'),
    _source('SOUND', 'Ebb Software PlayStation 撰文：无对白与环境声',
            'https://blog.playstation.com/?p=381931', 'developer_explanation',
            '游戏没有口头对白|环境、画面和声音共同表达空间及叙事',
            '只用 PC 同样存在的音画设计。DualSense 独占触觉不纳入题面。'),
    _source('OPEN', 'Pure Xbox 第一幕实玩：螺旋塔、轨道与两座台',
            'https://www.purexbox.com/guides/scorn-act-1-1-walkthrough-how-to-open-the-door-and-solve-the-egg-wall-puzzle',
            'firsthand_gameplay_reference', '开场锁门、螺旋塔与升降机|塔顶轨道俯视图和可变轨道|移舱与另台取舱的职能',
            '只采用房间、轨道面板和移舱结构。无需使用原版手柄键位、格子顺序或剧情暴力细节。'),
    _source('SLIDE', 'Gamepur PC 实拍：墙面滑轨与发光槽',
            'https://www.gamepur.com/guides/how-to-solve-act-1s-sliding-puzzle-in-scorn',
            'firsthand_gameplay_reference', '墙上有单格与连在一起的滑动舱|白点目标、发光槽、另一座取舱台',
            '以画面核对可动部分和玩家可观察的区别，不照录解谜步骤。'),
    _source('TREE', 'Pure Xbox 第一幕后半段实玩：灯树和两侧装置',
            'https://www.purexbox.com/guides/scorn-act-1-2-walkthrough-how-to-solve-the-light-tree-puzzle',
            'firsthand_gameplay_reference', '中央灯树、活动机械和两侧供能装置|控制机械将组件装入点亮的位置',
            '只取两头装置、控制台和灯树部件，不引入作战过程。'),
    _source('RING', 'Pure Xbox 第二幕实玩：红色大厅和转环锁',
            'https://www.purexbox.com/guides/scorn-act-2-walkthrough-how-to-complete-the-spinning-lock-and-red-plant-puzzles',
            'firsthand_gameplay_reference', '开场荒地、绿色洞口、可改变接口的通道|外圈旋转与卡嗒声、局部遮板|红槽与白环对接、第一盏门钥匙灯',
            '照实描述画面和声响，不给锁的解法步骤，不假设游戏内有记录或跳关功能。'),
    _source('NODE', 'Pure Xbox 第三幕实玩：双光门、圆舱和联动节点',
            'https://www.purexbox.com/guides/scorn-act-3-walkthrough-how-to-solve-the-turning-node-puzzles',
            'firsthand_gameplay_reference', '补给站可给游戏内装置补充|两灯/三灯门与升级钥匙|圆舱、分层通道、可转隔墙|齿轮联动和点灯面板',
            '只使用可看见的反馈、移动路线和游戏数值；不采用任何打斗细节。'),
    _source('MAZE', 'Pure Xbox 第四幕实玩：迷宫模组及轨道车',
            'https://www.purexbox.com/guides/scorn-act-4-walkthrough-how-to-solve-the-rotating-maze-puzzle',
            'firsthand_gameplay_reference', '需升起三块迷宫模组|旋转迷宫移动白点向红色中心|迷宫平台升降与后续轨道车',
            '只问游戏机械与场景路线，不描述敏感建筑细节或具体过关步骤。'),
    _source('HALL', 'Pure Xbox 第五幕实玩：列车、建筑和阶梯',
            'https://www.purexbox.com/guides/scorn-act-5-walkthrough-how-to-beat-the-krang-boss-fight',
            'firsthand_gameplay_reference', '下列车后到巨大的神殿式建筑|入口前的层级与主梯|厅内楼梯、雕像般构造与空间变化',
            '只核对列车抵达和可见建筑，不取实玩攻略的对战或敏感细节。'),
    _source('PCPLAY', 'PC Gamer PC 正式版实玩：场景转折与检查点',
            'https://www.pcgamer.com/scorn-review/', 'firsthand_gameplay_reference',
            '机关靠观察理解|前后段建筑风格变化|失败后可从已到达的检查点重试',
            '不假设玩家随时手动存档。反思题只问经历过的失败重试或亲眼看到的场景。'),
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
            'source_ids': ['SCORN253_' + key for key in references.split()],
            'modes': [],
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'options': [
                {'id': identifier, 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for identifier, (label, signal) in zip('ABCD', options)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按玩过的地点回答。机关题只问观察或操作的先后，解出谜题不影响计分。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


QUESTIONS = [
    _slot(1, '刚进陌生区域', '分辨辨认路线、主动探索和留意布景。', (
        ('螺旋塔脚下', '你刚来到螺旋塔脚下。塔顶能上去，地上的轨道也通向旁边的房间。先去哪？', 'OPEN DESIGN', (
            ('上塔，从高处看一看路怎么连起来', 'navigation_information_review'),
            ('下层沿轨道走，想知道旁边机器是做什么的', 'w'),
        )),
        ('第二幕荒地尽头', '出了第二幕的荒地，前面是可以进去的建筑。走进去前，你会先做什么？', 'RING STEAM', (
            ('回头看看荒地和这座建筑的轮廓', 'a'),
            ('直接进去，看看下一处机关是什么', 'w'),
        )),
        ('站在神殿外', '轨道车把你送到神殿外。主阶梯能上去，站台边也能看向两侧。你先去哪？', 'HALL DESIGN', (
            ('沿大阶梯往上，先看主厅里面', 'w'),
            ('先在站台看侧边和主入口怎么接起来', 'navigation_information_review'),
        )),
    )),
    _slot(2, '墙面滑轨怎么起手', '比较先读局面、做一次实际试验和提前安排移动。', (
        ('发光槽前的滑动舱', '墙上一排舱能沿轨道滑，尽头有发亮的槽。你接过移舱台，第一步想怎么做？', 'SLIDE OPEN', (
            ('顺着轨道先看一遍，找哪一块挡在中间', 'puzzle_state_review'),
            ('移动一块能挪的舱，看看它能滑多远', 'f'),
            ('先在脑子里排一下哪几块要先让开', 'puzzle_action_plan'),
        )),
        ('发现连在一起的舱', '你发现有两个舱连成一块，旁边还有单舱能挪。你是先动单舱还是先看连块的去路？', 'SLIDE OPEN', (
            ('先动一只单舱，让面前空出一格再看', 'p'),
            ('先看连块整条能走的方向，再排移动顺序', 'puzzle_action_plan'),
        )),
        ('第一只舱从亮槽离开之后', '取过第一只舱后，墙上多了空位，还有另一块带白点的舱。你会怎么开始这一轮？', 'SLIDE OPEN', (
            ('先观察白点舱和空位的关系，计划一下怎么让路', 'puzzle_action_plan'),
            ('利用刚多的空位做一次移动，看看局面怎样变', 'f'),
        )),
    )),
    _slot(3, '轨道台上改线', '比较从俯视图推断路线、实地验证或回到已知目的地。', (
        ('从塔顶看轨道', '螺旋塔顶的控制台把环形轨道整个展示出来。你准备先看图还是先拨一个可改的岔口？', 'OPEN', (
            ('先看图，弄清每个岔口接的是哪段', 'puzzle_state_review'),
            ('先拨一处，看看俯视图上哪里接通了', 'f'),
        )),
        ('轨道设过一次之后', '你刚在塔顶改过一处轨道。车还在下层，台上能继续看全图。你先做什么？', 'OPEN', (
            ('继续看全图，先把车下一步走哪想好', 'puzzle_action_plan'),
            ('下楼认一下这个岔口，实地看看刚才改了什么', 'f'),
        )),
        ('走到轨道分出的房间', '你沿下层轨道走到一条分线。手边能看到升降机，另一头还有没走过的轨道。你先去哪里？', 'OPEN DESIGN', (
            ('先坐升降机，弄清分线通到哪一层', 'w'),
            ('先弄清地上轨道的去向，想把这一区域接起来', 'navigation_information_review'),
        )),
    )),
    _slot(4, '读懂陌生控制台', '区分听、看与按一下确认装置反应。', (
        ('第一次碰到会转的锁', '第二幕的锁环开始转了，每转到一处会响一声。你先听一圈，还是看准时机动手？', 'RING', (
            ('先听响声在哪出现，看它会不会重复', 'puzzle_state_review'),
            ('按自己刚注意到的节拍试一次，看锁环怎么变', 'f'),
        )),
        ('只看得见一半的锁', '一块遮板挡住转环的一半。露出来的部分还能看，声音也听得见。你先靠哪条线索？', 'RING SOUND', (
            ('主要听卡嗒声，先从声音判断什么时候动', 'p'),
            ('先盯住露出的部分，想看清每圈是怎么转的', 'puzzle_state_review'),
        )),
        ('开场那扇不响应的门', '开头一扇门打不开。旁边有几个圆形灯位，另一条走廊能走。你先做什么？', 'OPEN', (
            ('多看一眼灯位，记住门缺的是什么', 'device_status_review'),
            ('转身走另一条路，先认识这里的机关', 'w'),
        )),
    )),
    _slot(5, '几个零件得一起对上', '比较先识别联动、预想操作或直接试一种变化。', (
        ('第三幕联动灯轮', '几只轮子连在一起，转一只会带动别的。要让面板的点都亮，你会先做什么？', 'NODE', (
            ('先看转一只实际会带动哪几只', 'f'),
            ('先对比没亮的位置，想好几只轮子的落点', 'puzzle_action_plan'),
        )),
        ('白环与红槽', '红色大厅里，四个白环要和红槽对上。你会先把哪一部分弄清楚？', 'RING', (
            ('先试对上一枚，看看其它白环怎样跟着动', 'f'),
            ('先比一比红槽的远近，想好从哪枚开始', 'puzzle_action_plan'),
        )),
        ('移舱台和取舱台', '墙面滑轨前有两座台。一座能挪舱，另一座能从亮槽取东西。你会先看哪一站？', 'OPEN SLIDE', (
            ('先看亮槽和取舱台，弄清目标位置', 'device_status_review'),
            ('先去移舱台，试一块舱检验它怎么移动', 'f'),
        )),
    )),
    _slot(6, '记下门还是换条路', '分辨立即推进、查看旧路可用性和观察新的通道。', (
        ('升到两盏灯', '第三幕的钥匙刚多亮一盏灯。你知道升降机旁有扇两灯门，也还有没看完的这一段。先做什么？', 'NODE', (
            ('回升降机旁开门，看看这次打开哪条路', 'stated_objective_progress'),
            ('先把眼下没走完的地方看清，再回去', 'w'),
        )),
        ('三灯门与转动的墙', '升降机上方有三灯门，还有台能转动楼下隔墙的控制器。钥匙还差一盏灯。你先看哪处？', 'NODE', (
            ('去看隔墙的控制器，想知道它能开出什么路', 'p'),
            ('先看门上的灯位，弄清回来时要对上哪一盏', 'device_status_review'),
        )),
        ('第一次遇见一灯门', '刚望见螺旋塔时，左边有扇一灯门，眼下还开不了。右边走廊能走。你先做什么？', 'OPEN DESIGN', (
            ('看一眼门上的灯位和它所在的地方，回头好认', 'navigation_information_review'),
            ('转去右边走廊，先看看还能通到哪', 'w'),
        )),
    )),
    _slot(7, '供能和升降装置', '比较观察空间变化、安排装置顺序和直接去下一段。', (
        ('灯树的空位', '第一幕的灯树还有空位，中央控制台可用，两侧也有没看完的装置。你先去哪里？', 'TREE', (
            ('上中央台，先看灯树哪里需要装部件', 'device_status_review'),
            ('沿两侧找还能取到的部件', 'stated_objective_progress'),
        )),
        ('正在上下移动的圆舱', '第三幕有一只圆舱在平台间来回升降。你已打开新的上层入口。你准备先做什么？', 'NODE', (
            ('看一趟圆舱怎样停靠，好认出上层出口', 'navigation_information_review'),
            ('趁它回到底层就进去，先到新入口看看', 'w'),
        )),
        ('升起来的迷宫台', '有一组迷宫模组已经升到平台，有别的模组没升上来。你会在这里停一下还是接着找？', 'MAZE', (
            ('先看升上来的那组，想知道它怎么嵌进整座台', 'device_status_review'),
            ('先去找剩下的模块，再回来研究拼好的台子', 'stated_objective_progress'),
        )),
    )),
    _slot(8, '面前堵住时还能做什么', '分辨改换观察角度、验证装置关联与保留当下资源。', (
        ('转不出路的迷宫', '迷宫里的白点被墙挡住。控制台能切到别的迷宫面。你会先做什么？', 'MAZE', (
            ('先看这一面的出口和墙，再选要切的一面', 'puzzle_action_plan'),
            ('先换到另一面，看看白点有没有新走法', 'p'),
        )),
        ('两只带缺口的大转轮', '第三幕的通道被一只大轮挡住，另一只轮也有能通过的缺口。你会先动台子还是看高处？', 'NODE', (
            ('先用控制台转一只轮，确认它会打开哪层', 'f'),
            ('先往上看两只轮和长廊怎样对齐，再决定动哪只', 'puzzle_action_plan'),
        )),
        ('手边已能开启的门', '开场房间里门刚被控制台打开。你还看得见刚才走过的装置和一条新通路。你下一步做什么？', 'OPEN DESIGN', (
            ('沿新通路走，看看门后是什么', 'w'),
            ('趁走近门时看一眼开门的结构，记住它怎么移动', 'f'),
        )),
    )),
    _slot(9, '这个地方以前用来做什么', '辨认关卡是作为叙事、构图还是路线来记住。', (
        ('先看到螺旋塔的高处', '回想第一次看见螺旋塔。哪件事更像你当时特意做过的？', 'OPEN DESIGN', (
            ('停下来打量塔和周围房间摆在一起的样子', 'a'),
            ('盯住塔下的轨道，想知道它把东西运去哪里', 's'),
        )),
        ('进了红色大厅', '回想第二幕那座红色大厅。你花时间看的是什么？', 'RING DESIGN', (
            ('红光打在垂下来的几组装置上时的样子', 'a'),
            ('装置随操作起落的次序，想懂它们在做什么', 'p'),
        )),
        ('从暗色通道走进神殿', '回想坐轨道车抵达神殿后，你最想多看什么？', 'HALL PCPLAY', (
            ('看台阶和大厅的比例，感受空间一下子放大', 'a'),
            ('想神殿和之前满是机关的地方有什么关系', 's'),
        )),
    )),
    _slot(10, '卡住后做过什么', '分辨以单次反馈推进、预先整理局面与有目的地重试。', (
        ('白点舱暂时挪不动', '回想白点舱被其它舱堵住的那次。你后来是怎么继续的？', 'SLIDE OPEN', (
            ('先在心里整理空位，再定哪些舱要让路', 'puzzle_action_plan'),
            ('先试着腾出一处空位，看接下来还能怎样滑', 'f'),
        )),
        ('重新试转环', '回想转环按钮没按到一次之后。你下一轮做的哪件事更多？', 'RING', (
            ('多转一圈，练自己把声音和按下的时机对上', 't'),
            ('换一个盯的位置，看之前判断错在哪', 'f'),
        )),
        ('回到检查点重新走', '回想《蔑视》把你送回之前检查点的那次。重新出发时你做了什么？', 'PCPLAY STEAM', (
            ('重走刚才那段，专心处理之前没掌握的地方', 't'),
            ('先重新看了看通道，想补上第一次没看见的细节', 'w'),
        )),
    )),
    _slot(11, '没有对白时怎样跟故事', '比较关注角色处境、光线和机关透露的世界信息。', (
        ('初醒时的房间', '回想开场接过控制后的第一段。没有人告诉你发生了什么，你最想先知道哪件事？', 'OPEN STEAM SOUND', (
            ('想知道角色为什么会独自出现在这里', 'r'),
            ('想从门和走廊的形状认出这里原来是什么地方', 's'),
        )),
        ('灯树启动时', '回想第一幕灯树有了反应的那次。你更留意了哪一处？', 'TREE DESIGN SOUND', (
            ('看整个房间亮起和发声的那一刻', 'a'),
            ('看主角继续往前时发生的变化，想弄懂这一幕在讲什么', 's'),
        )),
        ('后来走回螺旋塔', '回想你在第三幕又看到螺旋塔时。认出老地方后，什么最吸引你？', 'NODE OPEN', (
            ('熟悉的布置突然和之前那次走在这里接上了', 'h'),
            ('想知道从新的楼层过去，和第一次走的路有什么关系', 'p'),
        )),
    )),
    _slot(12, '从哪种反馈记住一处', '区分音画记忆、线索回看与对装置反馈的主动观察。', (
        ('第一次从塔顶下去', '回想从螺旋塔回到地面。你当时曾特意停下看过什么？', 'OPEN DESIGN SOUND', (
            ('看绕塔的线条和下层的灯，想记住这个画面', 'a'),
            ('看刚才在台上拨的轨道，和脚下的岔口是否对得上', 'f'),
        )),
        ('第一次给装置补给', '回想第三幕的补给站。启动装置之后，你把注意力留在哪？', 'NODE SOUND', (
            ('看随身装置补了多少', 'device_status_review'),
            ('听它运转的声音和整个房间的回响', 'a'),
        )),
        ('转轮开了通道', '回想第三幕大轮转开一条路的一次。刚看到开口时，你最想接着看什么？', 'NODE DESIGN', (
            ('想看看另一侧藏了什么，先走过去', 'w'),
            ('想认清这个开口和刚见过的另一层怎样对上', 'p'),
        )),
    )),
]


PACKS = [pack(
    'scornpc253', '蔑视', ['steam-698670'],
    'Steam Windows 单人本体：机关、路径与环境叙事', QUESTIONS,
    notes=(
        '题面用墙面滑轨、声音、节点亮灯等能直接识别的游戏信息。',
        '未到后续幕时可换到较早场景。路线题只使用当时已开放、已看见的交互。',
    ),
)]
PACKS[0]['author_review'] = 'source_checked_and_editorially_revised'
