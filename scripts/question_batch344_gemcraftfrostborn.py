from question_authoring import SIGNALS, pack


PREFIX = 'GCFW1106530'
NEWS = 'https://steamcommunity.com/app/1106530/allnews/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Game in a Bottle Steam Windows 独立版商品', 'https://store.steampowered.com/app/1106530/?l=schinese', 'developer', '2020 独立原作、霜狱与 Spiritforge、六类宝石、进程和控制。', '商店无官方简体中文界面，关键术语保留英文对照。'),
    reference('BUILD', 'Windows 正式 public 6397859 公共记录', 'https://steamdb.info/app/1106530/depots/', 'store_build_history', 'Windows 内容仓与 2021-03-17 UTC 的公开构建。', '不混 Chasing Shadows、Legacy Collection 或早期 Flash。'),
    reference('UPDATE', 'Game in a Bottle v1.2.1 和 Iron 更新公告', NEWS, 'developer', '铁人档独立玩法、限定资源与藏匿箱、完整试炼、A5 和 A6。', '铁人档不含经验升级、特性、护符、耐久或试炼。'),
    reference('RELEASE', '开发者发行及上市时的实际玩法说明', 'https://gameinabottle.com/blog/page/2/', 'developer', '未分配技能点加初始魔力，藏匿箱分布，暂停时可移动和合成。', '开发期不确定项以 Steam 末版为准。'),
    reference('MAP', '开发者章节地图说明', 'https://gameinabottle.com/blog/2019/03/gcfw-dev-update-chapter-map/', 'developer', 'Z 至 A 分区、关卡令牌带三种模式进度灯、独立耐久。', '关卡代号由 Windows 实玩核对。'),
    reference('MODES', '开发者模式和战斗特性日志', 'https://gameinabottle.com/blog/2019/07/gcfw-dev-update-battle-modes-and-traits/', 'developer', '旅程、耐久、试炼各自布局和记录；试炼固定法术与魔力；特性预期取舍。', '不依赖预发行数值细节。'),
    reference('SKILLS', '开发者本作技能页', 'https://gameinabottle.com/blog/2019/06/gemcraft-frostborn-wrath-development-update-skills/', 'developer', 'Orb of Presence、Seeker Sense、Pylons 是此作技能。', '只用本作中见于发行版的技能。'),
    reference('PUZZLE', '开发者护符拼图说明', 'https://gameinabottle.com/blog/2019/09/gcfw-dev-update-talisman/', 'developer', '5×5 格、暗影核心开格或强化、碎片形状收藏、边角方向限制。', '实际行列符文奖励另用 PC 实测。'),
    reference('RUNES', 'Steam PC 符文拼图实测', 'https://steamcommunity.com/sharedfiles/filedetails/?id=1981650661', 'firsthand_gameplay', '同符文横排加初始魔力，异符文竖列加每波魔力，灯显示成组。', '不采用可能被调过的公式或数值。'),
    reference('GUIDE', 'Windows PC 玩家实际按键和系统记录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3443923615', 'firsthand_gameplay', '宝石合成、复制、收回、库存、波次结算、技能箱、关卡探索。', '不采用路线和战斗优化建议。'),
    reference('FIELDS', 'Windows PC 实玩地图与藏匿箱图记', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2009452947', 'firsthand_gameplay', '关卡分区、技能和特性来源、另开的路线地图。', '不使用记录后续尚待验证的格。'),
    reference('TRIAL', 'Windows PC 公开的前期试炼录像', 'https://www.youtube.com/watch?v=HVZpvAjWsZY', 'firsthand_gameplay', 'W1 到 W4、V1 到 V4、S1 到 S4 的试炼入口和地图变化。', '只取界面记录。'),
    reference('TRIALSB', 'Windows PC 后期试炼实玩记录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2452283686', 'firsthand_gameplay', '试炼锁定技能护符与资源，关卡为独立谜题。', '主要题干不借用现成解法。'),
    reference('CNPLAY', '哔哩哔哩霜诞难度 PC 全流程实录', 'https://www.bilibili.com/video/BV1RL41147JC?p=23', 'firsthand_gameplay', '中文玩家用名霜诞之怒，W 区、A4 及旅程剧情实录。', '为中文社区别名及实玩证据。'),
    reference('ALIAS', '凤凰游戏中文 PC 商品名', 'https://www.fhyx.hk/item/4242.html', 'store_build_history', '使用宝石争霸寒霜之怒中文名，App 与发行日期对应。', '零售译名，游戏官方仍为英文字面。'),
    reference('REVIEWS', 'Steam 商品简中评测公开统计', 'https://store.steampowered.com/app/1106530/GemCraft__Frostborn_Wrath/?curator_clanid=7250410&l=schinese', 'store_build_history', 'Steam 商品页显示 56 篇简体中文评测。', '评测量非玩家数，变动以 Steam 实际显示为准。'),
]


SLOTS = [
    ('现在点地图哪一格', '安排宝石争霸霜诞篇三模式及独立进度。', [
        ('W1 的旅程过了，相邻的新关也开了。你先去新关，还是回 W1 把固定配置的试炼过一遍？', 'CNPLAY TRIAL MAP MODES',
         [('去新关，想看看地图下一块有什么', 'w'), ('回 W1 试炼，想解出这道固定的小谜题', 'q')]),
        ('刚点亮一格的旅程标记。你开同一格的耐久，还是再把旅程打一遍试试新的技能？', 'MAP MODES RELEASE',
         [('开耐久，想看看从第一波打能到哪里', 'k'), ('重打旅程，这张图最方便试新技能', 'r')]),
        ('地图上旧关已经开了三种模式，还只亮两个灯。今天时间只够一局，你补第三个灯，还是向南开新格？', 'MAP MODES CNPLAY',
         [('补第三个灯，想让这个格子完整', 'b'), ('继续向南，这一片我还没走过', 'w')]),
    ]),
    ('进关前的技能点够不够', '在巫师技能、复用配置和初始魔力间分配。', [
        ('升级送了新技能点。进旅程关之前，你先给常用技能加几级，还是留一点换开局魔力？', 'RELEASE SKILLS GUIDE',
         [('加常用技能，想让已经顺手的玩法更稳定', 't'), ('先留一点，开局魔力宽松会舒服些', 'r')]),
        ('刚拿到存在之球（Orb of Presence）技能书。你立刻重分技能点试它，还是下一关继续用原配点？', 'SKILLS GUIDE RELEASE',
         [('换些点试它，想看看小球会是什么样', 'i'), ('维持原样，等下一个旧关再试', 't')]),
        ('你已经解锁寻影感知（Seeker Sense）。这次耐久前，你给它加点收暗影核心，还是把点留着当开局魔力？', 'SKILLS RELEASE GUIDE',
         [('加寻影感知，今天想攒护符要用的核心', 'b'), ('留给开局，先解决一开场就缺魔力的问题', 'r')]),
    ]),
    ('护符盘还有空格吗', '使用本作拼图边、格子和暗影核心开销。', [
        ('暗影核心只够花一处。你先开护符盘上的新格，还是升级已经塞进去的那块？', 'PUZZLE STEAM',
         [('先开格，包里还有一块正想装上去', 'b'), ('先升原来的，已经有合适的位置', 't')]),
        ('有块碎片加成很好，但形状刚好卡住。你换一块能直接塞进去的，还是用形状收藏把它改合适？', 'PUZZLE STEAM GUIDE',
         [('先装能放的，这一轮不想继续折腾', 'g'), ('翻形状收藏，想把看中的碎片留下', 'c')]),
        ('包里多出一块暂时用不上的边角碎片。你留它给以后拼，还是拆进形状收藏？', 'PUZZLE STEAM',
         [('留在包里，今后开新格可能用得上', 'y'), ('拆进收藏，先把这道形状收下来', 'b')]),
    ]),
    ('符文灯要亮哪边', '用横排和竖列的魔力奖励构造不同摆法。', [
        ('同一块护符碎片能凑齐横排同符文，也能凑齐竖列异符文。你先亮哪边的灯？', 'PUZZLE RUNES',
         [('亮横排，开局就有额外魔力更好用', 'r'), ('亮竖列，想让每一波都有魔力补上来', 'y')]),
        ('新碎片单件属性更好，但装上会熄掉横排加成灯。你保留现在的那一排，还是先试新碎片？', 'PUZZLE RUNES STEAM',
         [('留横排，已经到手的整组加成更舒服', 't'), ('装新片，我想看看它的属性能不能补回来', 'i')]),
        ('有两个位置都能把竖列的灯点亮。你保住现在的横排，还是把空格腾给想放的新角块？', 'PUZZLE RUNES',
         [('保住横排，两边都亮更合我的用法', 'q'), ('顾新角块，这次想按它的形状重拼', 'c')]),
    ]),
    ('清地图还是先开箱', '按仓所在模式和奖励安排专程与顺路路线。', [
        ('旅程打完才知道这张图的箱子在耐久里。你改开这张图的耐久找箱子，还是继续下一个剧情关？', 'RELEASE FIELDS MODES',
         [('回去开箱，想知道是不是还没见过的奖励', 'b'), ('继续剧情，等顺路时再找旧箱', 'w')]),
        ('旧关还有个没开的巫师箱。你现在用升过级的档回去拿，还是先去还没开过的章节？', 'RELEASE FIELDS CNPLAY',
         [('回头拿，之前看着没机会开挺惦记的', 't'), ('先开新章，看看路上还会遇到什么', 'w')]),
        ('在已开的铁人档里，新格能给首胜技能点，旧格的铁箱也没开。你把这局时间花在哪儿？', 'UPDATE FIELDS',
         [('打新格，想稳稳拿到首胜的点数', 'g'), ('回找铁箱，想看看错过了哪本技能书', 'b')]),
    ]),
    ('这一局加不加特性', '以正式特性倍率、片段稀有度与规则面板作为真实选择。', [
        ('老关的普通旅程很稳。你加一项已解锁的战斗特性重打，还是保留原规则刷巫师经验？', 'MODES STEAM RELEASE',
         [('加一项，想看看倍率上去后实际差多少', 'k'), ('留原规则，今天想稳稳拿到经验', 'r')]),
        ('想收更稀有的护符片。先把熟悉的特性调高一格，还是保留原等级，多开一种没玩过的特性？', 'MODES STEAM PUZZLE',
         [('熟特性调高，至少知道这一项会变什么', 't'), ('加一种新的，顺便看看它有什么意思', 'i')]),
        ('开试炼发现特性都是灰的，已经替你设好了。你接受这套继续试，还是退回旅程自己配？', 'MODES UPDATE TRIALSB',
         [('接受试炼，把现成规则当谜题解', 'k'), ('回旅程，我更想自己决定开哪些特性', 'c')]),
    ]),
    ('宝石在手里怎么处理', '用虚构宝石库存和品质功能取舍。', [
        ('背包里有两颗同阶宝石，魔力也还够。你合成一颗高阶，还是留两颗备用？', 'STEAM RELEASE GUIDE',
         [('合起来，想尽量把魔力集中到一颗', 'g'), ('留两颗，下一段需要换时还有余地', 'r')]),
        ('一颗宝石还在槽里，临时想试另一种颜色。你把旧宝石收回背包，还是先留着当前配置，等再攒一点魔力？', 'STEAM GUIDE RELEASE',
         [('收回再换，刚好能看出颜色不同在哪', 'i'), ('先保留，魔力多一点再改更从容', 'y')]),
        ('库存里现有颜色都很熟。魔力够复制一颗，也够另做一颗新颜色。你选哪种？', 'STEAM GUIDE',
         [('复制现有那颗，想继续用熟悉的组合', 't'), ('做一种新颜色，想看这局能不能用上', 'i')]),
    ]),
    ('要不要继续跑耐久', '区分下局目标、倍速和延长未来耐久的石头。', [
        ('这局耐久差一点就能拿到波次石。你重试这一格拿石头，还是先回旅程推进？', 'STEAM MODES GUIDE',
         [('重试，想把以后耐久能打的波数加上去', 'p'), ('回旅程，这次打到哪儿我心里有数了', 'w')]),
        ('熟悉那段耐久波次又到了。你开快进过掉前段，还是留原速看看新配点在前面有什么变化？', 'STEAM GUIDE RELEASE',
         [('开快进，时间留给还没过过的后段', 'g'), ('留原速，想知道新配点到底变在哪', 'q')]),
        ('两种宝石配法都想到一半。你先暂停，在这局对比库存和场面，还是先走完原来这局，下次挑一个方案换？', 'STEAM RELEASE GUIDE',
         [('暂停，在这局里仔细看看两种配法', 'q'), ('先照原思路走完，下次从头试另一个', 't')]),
    ]),
    ('离开霜狱后记住了什么', '把开篇、地图探索、靠近精魂熔炉的主线体验落到题面。', [
        ('想起刚离开冰牢，你先记得一路往南的分区图，还是最早把宝石拼出来摆进槽里的感觉？', 'STEAM CNPLAY MAP',
         [('那张分区图，越走越想知道南边有什么', 'w'), ('第一颗自己合出来的宝石，那个过程挺有意思', 'c')]),
        ('第一次玩到 A4 附近，你印象深的是终于回到 Spiritforge，还是看地图才发现自己已经点亮那么多格？', 'STEAM MAP CNPLAY',
         [('回到 Spiritforge，故事从冰牢一路赶到这里', 's'), ('那一整片亮起来的格，才看出自己走了多远', 'b')]),
        ('地图上早就通了旅程的旧关，你最后还特意点回去。更像是想补一盏进度灯，还是记得这张图适合试自己的配法？', 'MAP MODES GUIDE',
         [('补进度灯，进地图就会多看一眼空着的格', 'b'), ('试配法，熟悉这张图才看得出差别', 'i')]),
    ]),
    ('哪种成就感最明显', '从真的试炼、耐久和暗影核心开销回顾反馈。', [
        ('有道试炼就靠预设法术和魔力过了。你更记得终于想通的那一刻，还是结算出现的额外技能点？', 'MODES RELEASE TRIALSB',
         [('想通的那一下，试了几回终于知道怎么回事', 'q'), ('拿到点数，回旅程还能把想点的技能补上', 'g')]),
        ('耐久靠波次石变长以后，你先想起结算多拿到了一块石，还是下一局看到以前没玩到的波数？', 'MODES STEAM MAP',
         [('拿到石，之前就想把这个目标做完', 'b'), ('新波数，熟图玩到后面又有东西可看', 'w')]),
        ('终于攒够暗影核心时，你更记得护符盘多出的一格，还是把一直用着的碎片升上去的那一刻？', 'PUZZLE STEAM GUIDE',
         [('开新格，又能塞一块以前放不下的碎片', 'b'), ('升旧片，经常用的那块终于也有了进展', 'p')]),
    ]),
    ('回头看配点和结算', '回忆本作技能点、特性和铁人档的不同反馈。', [
        ('有次你特意空下技能点换魔力，回想起来，你更在意开场终于不紧张，还是想找另一个让开场舒服的配法？', 'RELEASE GUIDE SKILLS',
         [('开场不紧张了，这就够我下次继续这么配', 'r'), ('还想试别的，没准多点一个技能也能撑开场', 'i')]),
        ('开了比平时多的战斗特性才过一关。你更记得几次撑住的过程，还是额外经验把等级推上去？', 'MODES STEAM',
         [('撑住的过程，玩的当下比结算印象更深', 'p'), ('看经验条前进，练级目标确实有结果了', 'g')]),
        ('铁人档第一次靠开箱补上缺的技能。你更记得回旧图终于拿到书，还是带它第一次过了难住你的新关？', 'UPDATE FIELDS',
         [('旧图的箱子，之前没开一直心里痒', 'b'), ('新关过了，原来少的就是这一手', 'k')]),
    ]),
    ('一次停下来或突然看懂', '用模式规则、库存弹性与符文灯回望真实体验。', [
        ('第一次把护符灯拼亮，你更记得拼图终于能吻合，还是下一局看到开局魔力真的多了？', 'PUZZLE RUNES STEAM',
         [('拼得上，这个角形卡了我好一会儿', 'c'), ('开场魔力多了，才发现这排灯挺管用', 'q')]),
        ('最忙时靠暂停把库存理顺。后来你更喜欢这个随时能停住的节奏，还是喜欢恢复速度后立即看到改动生效？', 'STEAM GUIDE RELEASE',
         [('喜欢能暂停，慢慢看几颗宝石才舒服', 'r'), ('喜欢恢复那一下，改动有没有用马上能看', 'i')]),
        ('在 W 区试炼里看到同一张图换了固定配置，你记得更牢的是试炼的新解法，还是旅程里能按自己想法配的自由？', 'MODES TRIAL TRIALSB CNPLAY',
         [('新解法，限制一多反而记得比旅程牢', 'q'), ('旅程的自由，自己的配法还有地方改', 'c')]),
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
            'interpretation_boundary': '按 Steam Windows《宝石争霸：寒霜之怒》正式原版作答。Iron 档仅用于标明铁人档且亲历的题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.gemcraft-frostborn-wrath', '宝石争霸：寒霜之怒', ['steam-1106530'],
    'Steam Windows 独立版 v1.2.1（public 6397859）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('本作官方 Steam 名为 GemCraft - Frostborn Wrath，Windows 现行 v1.2.1。',
           '《宝石争霸：寒霜之怒》、《宝石争霸：寒怒》和《宝石争霸：霜诞之怒》为可核的中文称呼；Steam 已见 56 篇简中评测，无官方中文界面。',
           '主问题按 Frostborn 或 Chilling 档规则，铁人单独开档且只有替换题。',
           '只用本作的独立耐久、固定试炼、拼图护符、宝石和章节，不混追影或旧合集。'),
)]
