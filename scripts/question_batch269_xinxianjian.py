"""New Chinese Paladin questionnaire for the Windows Steam release."""

from question_authoring import SIGNALS, pack


PREFIX = 'NEWPAL695630'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', '软星：简体中文 Steam 本体资料',
              'https://store.steampowered.com/app/695630?l=schinese', 'developer',
              ['《新仙剑奇侠传 单机版》，原发行日 2001-07-21，Windows 更新版', '李逍遥、赵灵儿、林月如和阿奴'],
              '以 App 695630 为界，不含旧仙剑、电视改编或手游。'),
    reference('BUILD', 'SteamDB：Windows 正式构建 6364083',
              'https://steamdb.info/patchnotes/6364083/', 'store_build_history',
              ['2021-03-11 的产品正式构建 6364083'], '用可验证构建号标识，不推定额外可执行文件版本。'),
    reference('RELEASE', '大宇资讯年报：Steam 发行记录',
              'https://group.softstar.com.tw/tw/uploads/investors/1706509176_%E5%A4%A7%E5%AE%87107%E5%B9%B4%E8%82%A1%E6%9D%B1%E6%9C%83%E5%B9%B4%E5%A0%B1-%E9%9B%BB%E5%AD%90%E7%89%88.pdf',
              'developer', ['2017 年 10 月发行《新仙剑奇侠传》Steam 版'], '原产品年与 Steam 上架年分别记录。'),
    reference('BOXES', '首发报道存档：两款实体包装与相同游戏内容',
              'https://old.palhero.net/200211/news/newface/newface.htm', 'release_reporting',
              ['报道记录大宇发售会及两款包装，挚爱月如版、深情灵儿版的游戏内容相同'],
              '用于标明发行史，不当作 Steam 标题页可选择不同游戏。'),
    reference('GUIDE', 'Steam 版玩家逐段实测：迷宫、城镇与隐藏结局',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=3152083680&l=schinese', 'firsthand_gameplay',
              ['从罗刹洞到大理的道具、人物和场景', '苏州与扬州的实际可选项目', '女娲遗迹和两条隐藏结局条件'],
              '以作者本人玩过的 Steam 流程和地图核对；不取战斗建议、漏洞或现实做法。'),
    reference('VIDEO', '玩家 Steam Windows 实机：主剧情与两个隐藏结局',
              'https://www.youtube.com/watch?v=Ao_6hubSySE', 'firsthand_gameplay',
              ['Steam 版标题、角色画面、剧情和两个可见隐藏结局'], '仅取游戏内事件、台词和界面。'),
    reference('ROUTE', 'PC 玩家 Steam 版实测：市集道具与场景流程',
              'https://speedrunnote.blogspot.com/2020/10/newpal-steam-speedrun.html', 'firsthand_gameplay',
              ['梦境、余杭、苏州、扬州与后期的 Steam 版流程记录及部分道具点'],
              '只取常规游戏功能和场景，限时、刷取、漏洞和作战方法均不涉及。'),
    reference('MAPS', '玩家实测：仙灵岛、扬州城墙、锁妖塔、神木林地图',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=2486489375', 'firsthand_gameplay',
              ['路线图所列的 Steam 版具体迷宫与岔道'], '路径只用地形拓扑，不取怪物行为。'),
    reference('ACHIEVE', '软星：Steam 成就中的剧情节点',
              'https://steamcommunity.com/achievements/695630', 'developer',
              ['神木林遇阿奴、回到十年前后、普通结局'], '成就以普通剧情为佐证；隐藏结局另核实机。'),
    reference('SAVES', 'Steam 版玩家：游戏内的手动存读档',
              'https://steamcommunity.com/app/695630/positivereviews/?browsefilter=toprated&l=tchinese', 'firsthand_gameplay',
              ['正式 Steam 版界面可手动存档，试炼窟任务和五处遗迹'],
              '仅采用亲历者的游戏菜单和流程明细，不推定自动存档必定成功。'),
    reference('UI', 'Steam 版玩家实测：物品、角色和装备菜单',
              'https://steamcommunity.com/app/695630/reviews/?browsefilter=toprated&l=schinese', 'firsthand_gameplay',
              ['游戏技能和物品列表、手动存档、剧情所需物件可保留'], '只核对玩家操作，不采用优化或修改方案。'),
    reference('DALI', '玩家地图实录：大理城的店铺和线路',
              'https://www.bilibili.com/video/BV1194y1q7YP/', 'firsthand_gameplay',
              ['大理城走访、商店、宝物和方向'], '与 Steam 专页交叉核实，不引用其他系列版本。'),
    reference('END', '玩家完整录屏：普通结局和两条隐藏结局',
              'https://www.bilibili.com/video/BV1nW411o79i/', 'firsthand_gameplay',
              ['三条结局展示和对应 CG'], '只用于交叉核对共同剧情，Steam 版有无以 VIDEO 和 GUIDE 为准。'),
    reference('YUERU', 'Steam 版玩家亲测：月如路线和队伍变化',
              'https://steamcommunity.com/app/695630/discussions/0/755050863145375796/', 'firsthand_gameplay',
              ['Steam 原版实测可走月如隐藏路线，并验证剧情归队'], '不将玩家遇到的异常写成游戏机制。'),
]


SLOTS = [
    ('罗刹洞第一次岔路', '区分探查宝箱、直接顺着故事走和回应土怪的借剑请求。', [
        ('梦境里，打开神仙茶宝箱会碰见借纯阳剑的土怪。如果还没开箱，你会怎么走？',
         'GUIDE ROUTE VIDEO', [('开箱并借剑，想看看土怪之后会不会回来', 's'),
                               ('绕过宝箱，想试试从未遇见土怪的走法', 'i')]),
        ('开头又走进罗刹洞。眼前那段岔路通向宝箱，也能往迷宫深处走。你会先去哪？',
         'GUIDE MAPS VIDEO', [('先把岔路的宝箱翻完再走', 'c'), ('先往里走，想接着看这个梦怎么结束', 's')]),
        ('土怪已经开口借剑，纯阳剑还在装备栏。你会换上木剑把它借出去，还是留着这把剑？',
         'GUIDE UI VIDEO', [('换上木剑，把纯阳剑给他，看后面会不会还回来', 'o'),
                            ('留下手上的剑，想用现在的装备继续走', 'b')]),
    ]),
    ('盛渔村出发前', '区分照顾眼前的任务、先访村民和发现提前相遇的线索。', [
        ('婶婶病倒，张四哥能送逍遥去仙灵岛。你会先去洪大夫家拿他答应的东西，还是直接去码头？',
         'GUIDE ROUTE VIDEO', [('先去找洪大夫，把他前面交代的事办了', 'o'),
                               ('马上去码头，先走求药这条线', 'q')]),
        ('在盛渔村碰到丁香兰，她说姐姐有东西要送。你会去找丁秀兰，还是先往集市打听？',
         'GUIDE VIDEO', [('先去找丁秀兰，看看她准备了什么', 'o'), ('先去集市，沿着婶婶交代的事走', 'q')]),
        ('逍遥从仙灵岛回到码头，身上有婶婶等的紫金丹。旁边有个苗人少女，你会停下聊一句吗？',
         'GUIDE VIDEO STEAM', [('先搭话，想知道她到盛渔村来做什么', 'w'),
                               ('先回客栈，把紫金丹拿给婶婶', 'q')]),
    ]),
    ('苏州城里手头的钱', '区分留给自己装备、帮忙、送礼和搜集。', [
        ('苏州药铺里的小晶缺一百文，灵儿问要不要帮她。你正打算添装备，这笔钱还给吗？',
         'GUIDE VIDEO STEAM', [('给小晶，先把她眼前的事解决', 'o'), ('先留着，这趟钱要用在装备上', 'b')]),
        ('走到苏州林家附近，路边小贩有一支能送给灵儿的银钗。你会停下买，还是先去林家？',
         'GUIDE ROUTE VIDEO', [('停下来买给灵儿，想把这段小事留下', 's'),
                               ('先去林家，手头的钱留作下段的准备', 'b')]),
        ('苏州当铺门口，小豆子想要糖葫芦、茶叶蛋和糯米糕。背包正好够交，你打算怎么做？',
         'GUIDE ROUTE', [('给小豆子，想看看他会回送什么', 'c'), ('留在背包，路上还会用得着', 'b')]),
    ]),
    ('扬州到长安的小事', '区分何时花钱、是否延后离城和愿不愿补上人物后续。', [
        ('生锈铁剑还在背包。扬州磨刀师傅能做成青锋剑，要付钱并在离城前回来取。你会办吗？',
         'GUIDE ROUTE VIDEO', [('交钱托他磨，再留出一趟取剑的时间', 'g'),
                               ('把钱带去下一站，这次先不磨', 'w')]),
        ('去京城的路上，蛤蟆山的秀才来问能不能花钱请你同行。你打算怎么回？',
         'GUIDE VIDEO', [('答应，顺路陪他走一段', 'o'), ('先拒绝，我想按自己的路走', 'w')]),
        ('到了长安，蛤蟆山拾到的富商布包还在。你想先去尚书府，还是先找富商的家人？',
         'GUIDE ROUTE VIDEO', [('先去尚书府，接着看刘晋元那边', 'q'),
                               ('先去还布包，想给扬州那件事个交代', 's')]),
    ]),
    ('离开前怎么收拾队伍', '区分先用恢复点、留心装备和节省道具。', [
        ('灵儿在水月宫给了紫金丹，逍遥有些体力和真气没满。你先用宫里的泉水，还是直接回船？',
         'GUIDE VIDEO', [('用泉水补满，回去路上少用些道具', 'b'), ('直接去找张四哥，想尽快把丹药带回家', 'q')]),
        ('在血池拿到土灵珠和引路蜂后，你会马上用引路蜂出迷宫，还是再找找漏掉的箱子？',
         'GUIDE MAPS ROUTE', [('用引路蜂出去，接着回白河村', 'q'), ('先把剩下的角落找一遍，留着它最后出去', 'c')]),
        ('女娲神殿给了灵儿天蛇杖、圣灵披风和圣灵珠。要去祭坛了，你会先打开装备页吗？',
         'GUIDE UI VIDEO', [('先给灵儿换上这套装备，再去祭坛', 'b'), ('先看五灵珠的祭坛剧情，下一段再整理', 's')]),
    ]),
    ('神木林和大理的岔路', '区分沿主线推进、追着角色找东西和留心店铺。', [
        ('神木林的树枝一边能往上走，另一边还有鸟窝没看。你先去树顶，还是先搜这边？',
         'GUIDE MAPS ACHIEVE', [('先去树顶，继续找凤凰蛋壳', 'q'), ('先找鸟窝，看看这条枝上能捡到什么', 'c')]),
        ('阿奴能用风灵珠散开桃花林的雾。你正准备进大理，会先绕去桃源村吗？',
         'GUIDE MAPS VIDEO', [('绕去桃源村，看看雾后面是哪一处', 'w'), ('先去大理，把圣姑交代的东西找齐', 'q')]),
        ('到了大理，主线要去火麒麟洞，武器铺二楼还有间蛊店。你习惯先走哪边？',
         'GUIDE DALI VIDEO', [('先找进火麒麟洞的办法，把这一段走下去', 'q'),
                              ('先上二楼瞧一眼，看看店里有哪些新东西', 'c')]),
    ]),
    ('试炼窟里走多远', '区分达到目标就回、继续找遗迹和尝试独有机关。', [
        ('试炼窟里凑够圣姑要的傀儡虫了，下面还有没走的遗迹。你现在回去，还是继续下探？',
         'GUIDE SAVES MAPS', [('先回圣姑家交差，跟上灵儿的剧情', 'q'), ('继续下探，想把遗迹里的新仙术找出来', 'c')]),
        ('阿奴在试炼窟找到一个人进不去的小洞，之前在桃源村也带来了食蛊鸟。你现在会放它进去吗？',
         'GUIDE VIDEO', [('用食蛊鸟进去看，想试试临时换一种走法', 'i'), ('先走自己的路线，想把这一层认清楚', 'y')]),
        ('在试炼窟发现通往遗迹的蓝阵时，这一层还有岔路。你会先踏进去，还是把本层走完？',
         'GUIDE SAVES MAPS', [('先进蓝阵，看看里面跟外面有何不同', 'w'),
                              ('先把本层的岔路走清楚，找到箱子再回来', 'c')]),
    ]),
    ('不同结局要留下什么', '区分完成当前结局、为隐藏结局投入和保留重新选择的机会。', [
        ('想看灵儿的隐藏结局，已经备好了青龙碧血玉和所需物件。圣姑就在旁边，你会现在另存一格吗？',
         'GUIDE VIDEO SAVES', [('先另存，之后还想保留普通结局的走法', 'p'),
                               ('就从现在这格继续，想把这一条结局走到底', 'q')]),
        ('想走月如结局，还要把身上的钱用完。你在大理看到有人肯收全部钱，蛊店也有金蚕王。你先去哪？',
         'GUIDE YUERU DALI', [('去找肯收全款的人，一次处理掉剩下的钱', 'q'),
                              ('先去蛊店买所需物件，算算还剩多少文', 'y')]),
        ('为了灵儿的隐藏结局，你一路留了银钗。快交差时才发现少一件还能回去找的道具，你回去吗？',
         'GUIDE VIDEO UI', [('回去补，想看看这条没见过的结局', 'c'),
                            ('先交差，看这次一路走来的普通结局', 's')]),
    ]),
    ('回看几处水边', '区分场景装饰、路径机关和现场的人物回忆。', [
        ('想起仙灵岛，你更记得荷花一朵朵开出路，还是过桥以后水月宫的样子？',
         'GUIDE MAPS VIDEO', [('荷花池的过法，试出来时记得最牢', 'p'),
                              ('走进水月宫，眼前一下安静下来的样子', 'a')]),
        ('扬州有从客房翻到屋顶的一段。重玩走到那里，你更愿意多看檐角的画面，还是沿岔路找箱子？',
         'GUIDE MAPS ROUTE', [('多看看屋顶和夜里的城墙', 'a'), ('绕一趟岔路，看有没有漏下的箱子', 'c')]),
        ('神木林之后，阿奴能把桃花林的雾吹开。你更想再看进村那一刻，还是听阿桃把身世说完？',
         'GUIDE VIDEO ACHIEVE', [('再看雾散和桃林露出的画面', 'a'), ('再去问阿桃，想听清她和书生的事', 's')]),
    ]),
    ('伙伴出现的那一刻', '区分人物间的照顾、对话关系与自己想继续追的故事。', [
        ('第一次到苏州，刘晋元在客栈留逍遥和灵儿过夜。你更想重玩客栈的交谈，还是去看林家擂台怎样开场？',
         'GUIDE VIDEO STEAM', [('在客栈多看一会儿，记得他们是怎么聊熟的', 'o'),
                               ('去看擂台开场，想重温月如是怎么出场的', 's')]),
        ('神木林后，阿奴答应把孵化后的蛋壳给逍遥。回想她的出场，你更记得她和逍遥的约定，还是她想找水灵珠的缘故？',
         'GUIDE VIDEO ACHIEVE', [('记得两人把东西说清楚、约好帮忙的时候', 'o'),
                                 ('更想追着水灵珠，看阿奴为什么一直惦记它', 's')]),
        ('在尚书府听过彩依和刘晋元的事。想到这段，你更记得在府里问消息，还是慢慢弄清他们之间的误会？',
         'GUIDE VIDEO ACHIEVE', [('在尚书府问过的几个人和线索', 'p'),
                                 ('彩依和晋元各自怎么想，后来才明白的地方', 's')]),
    ]),
    ('十年前和眼前的大理', '区分对照线索、读人物前史和继续走当下剧情。', [
        ('逍遥在女娲神殿回到了十年前。回想这段，哪件事更让你有兴趣继续走？',
         'GUIDE VIDEO ACHIEVE', [('遇到阿蛮，弄清她和阿奴的关系', 's'),
                                 ('看旧时的南绍和眼前的大理怎么接在一起', 'p')]),
        ('十年前的罗刹洞和开头的梦境呼应。重玩时你更愿意比对两段迷宫，还是去看当初借出去的剑能不能再见？',
         'GUIDE MAPS VIDEO', [('边走边认岔路，看洞里的变化', 'p'), ('回去找土怪，想把开头的那句约定接上', 's')]),
        ('阿奴带逍遥去女娲神殿后，故事回到了十年前。读这段时，你更牵挂目前的灵儿，还是想多了解她小时候的事？',
         'GUIDE ACHIEVE VIDEO', [('想着回到眼前，看看灵儿休养得怎么样', 'o'),
                                 ('把十年前这段走完，想弄懂以前发生了什么', 's')]),
    ]),
    ('从标题再回到哪一段', '区分回到完成过的主线、继续看隐藏分支和回味早期事件。', [
        ('Steam 版已经通关一次。再打开游戏时，你想从旧档接着补一个隐藏结局，还是开新局回余杭？',
         'STEAM VIDEO GUIDE SAVES', [('读还来得及补条件的档，试一条没看过的结局', 'c'),
                                     ('开个新局，再走一遍余杭客栈和仙灵岛', 'h')]),
        ('你已经看过普通结局和一个隐藏结局。再打开存档时，你更想回到熟悉的收尾，还是继续找另一个结局？',
         'END VIDEO ACHIEVE SAVES', [('重温熟悉的收尾，想再看看人物如何告别', 's'),
                                     ('按还缺的条件留东西，准备去补另一个结局', 'c')]),
        ('月如隐藏结局之后还有八年后的故事。玩过那一段，你更想回头看逍遥和忆如，还是再探一次隐龙窟？',
         'GUIDE VIDEO YUERU', [('把八年后的人物故事再走一遍', 's'),
                               ('再走一次隐龙窟，看看这个熟地方还有什么', 'w')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '请按自己实际玩过的《新仙剑奇侠传》Windows 单机版剧情作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.new-chinese-paladin-steam-pc', '新仙剑奇侠传 单机版', ['steam-695630'],
    '2001 年重制作品的 Windows Steam 更新版',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 695630，正式构建 6364083（2021-03-11）。产品于 2001 年发行，大宇在 2017 年 10 月推出 Steam 版。',
        '2001 年“深情灵儿版”“挚爱月如版”为两款实体包装，游戏内容相同；Steam 的两个隐藏结局由本体前后条件触发。',
        '题目只使用 Steam Windows 单机版内的场景、道具与菜单，排除 95/98 版、电视剧、手游和玩家调整版。',
    ),
)]
