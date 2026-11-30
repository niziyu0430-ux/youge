"""Our Life: Beginnings & Always, Steam Windows base game (1129190)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {
        **source('OL275_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


_WIKI = 'https://ourlife.fandom.com/wiki/'
_SUFFIX = '_(Our_Life:_Beginnings_%26_Always)'

SOURCES = [
    _source('PC', 'Steam：Our Life: Beginnings & Always',
            'https://store.steampowered.com/app/1129190/Our_Life_Beginnings__Always/?l=schinese',
            'official_product', 'Steam 1129190，Windows 版免费本体|四个成长阶段|Cove 的性格和穿着变化',
            'Steam 中文商店界面不代表作品支持中文。以下中文情境为原创，保留英文专名用于定位。'),
    _source('DEV', 'GB Patch 官方发行页与开发组答复', 'https://gbpatch.itch.io/our-life',
            'official_product', '四阶段年龄 8、13、18、23 岁|成长中重设名字和代词|Cove 性格可以随选择变化，也能手选',
            '本体中的定制与称呼为准，不用可选的额外名字配音包和续作功能。'),
    _source('SPOT', 'GB Patch：本体功能与选择演示', 'https://www.youtube.com/watch?v=SX-NLIcc04I',
            'developer_gameplay', 'Cove 的关系选择、阶段菜单、选项顺序、一段时间后的小事呼应',
            '只用本体公开机制，不照录演示台词。'),
    _source('FREE4', 'GB Patch 公告：免费第 4 阶段上线',
            'https://gbpatch.itch.io/our-life/devlog/294785/step-4-launch-sept-18th-2021',
            'developer_patch_notes', '2021 年 9 月 18 日上线免费尾声|从前三阶段流程进入|本体 Cove 尾声',
            '婚礼篇和另两位角色的付费尾声不在本题包。'),
    _source('DLC1', 'GB Patch：阶段 1 付费扩展边界', 'https://gbpatch.itch.io/our-life-step-1-dlc',
            'official_product', '付费的 Library、Ghost、Barbecue、Runaway 和 Sleepover',
            '用于确认五篇付费内容不进入免费本体情境。'),
    _source('DLC2', 'Steam 发行方：阶段 2 付费扩展边界',
            'https://store.steampowered.com/app/1464061/Our_Life_Beginnings_Always_Step_2_Expansion/?l=english',
            'official_product', '付费的 Mall、Birthday、Summerwork、Escapade 和 Soiree',
            '不使用付费内容或 Derek 独立路线。'),
    _source('DLC3', 'GB Patch：阶段 3 付费扩展边界',
            'https://gbpatch.itch.io/our-life/devlog/243325/our-life-step-3-dlc-launch',
            'developer_patch_notes', '付费的 Reflection、Late Shift、Serendipity、Boating 和 Happiness',
            'Hang 使用 Cove 版，不用 Baxter 版。'),
    _source('S1', '本体 Step 1 实玩场景与选项记录', _WIKI + 'Step_1' + _SUFFIX,
            'firsthand_gameplay_reference', '房间里的海边收藏|Shopping 街头魔术和挂件|Grown Up 扮大人|Long Day 山坡看云|Sandcastle 装饰和旧事|Fireflies 邀请与游戏',
            '根据已开放选项设问，避免把分支当成每周目都会发生。'),
    _source('VIDEO1', 'Steam 版第一阶段实机：购物、扮大人和漫长的一天',
            'https://www.youtube.com/watch?v=lrN9ZUkyyZY', 'firsthand_gameplay_video',
            'Shopping、Grown Up、Long Day 的本体流程和交互文字',
            '只使用公开场景和实机做法。'),
    _source('S2', '本体 Step 2 实玩场景与选项记录', _WIKI + 'Step_2' + _SUFFIX,
            'firsthand_gameplay_reference', 'Kyra 邀请吃午餐并选择餐厅|Wave 冲浪选项|Growing 免费记忆|Family 和 Lee 的家庭节目|Dinner 给鱼取名|Road Trip 红木公园房车和阁楼|尾声送别',
            '只用已开放的免费回忆和家庭情境。'),
    _source('S3', '本体 Step 3 实玩场景与选项记录', _WIKI + 'Step_3' + _SUFFIX,
            'firsthand_gameplay_reference', 'Hang 海边聚会|Errands 农贸市场的软糖|Talks 房间窗边、童年旧事|Charity 海边志愿活动和慈善晚宴甜点|Drive 公路旅行换班选项、Kyra 的电话',
            '仅使用成年后的非露骨日常，不用付费篇章牵涉的后续结果。'),
    _source('SING', '开发者发行页：玩家记录 Family 的实际登台选项',
            'https://itch.io/post/10312023', 'firsthand_gameplay_reference',
            '13 岁 Lee 的家庭节目，可一起唱歌、弹乐器；没演出可留下看电影',
            '只用搭档方式和家庭节目，避免挪用玩家自述的其他分支。'),
    _source('PRON', 'GB Patch 开发者：更换称呼的位置',
            'https://steamcommunity.com/app/1129190/discussions/0/4594236462780707619/', 'developer_gameplay_notes',
            '本体每个成长阶段开场可修改名与代词',
            '以开发者回复为准，仅使用阶段开头的界面。'),
    _source('S4', '本体 Step 4 Cove 尾声实玩场景记录', _WIKI + 'Step_4' + _SUFFIX,
            'firsthand_gameplay_reference', '返乡车窗|Noelani 周年晚餐致词|老游乐场|两家人吃早饭、朋友来访和婴儿照|离开前海边看日出',
            '仅采用免费 Cove 线，关系、此前选择及已经解锁的插图明确写成条件。'),
    _source('CG', '免费本体插图逐张核对', _WIKI + 'CGs' + _SUFFIX,
            'firsthand_gameplay_reference', 'Long Day 插图|Wave 冲浪图|关系符合时 Road Trip 邀请 Cove 上阁楼|尾声车窗及周年晚餐插图',
            '鉴赏仅看已开放画面；回玩剧情通过先前存档。'),
    _source('UI', '原版 PC 实机研究：选择与界面画面',
            'https://press-start.gla.ac.uk/press-start/article/download/321/186/2107',
            'firsthand_research_with_captures', 'PC 底栏 LOG、AUTO、SAVE、LOAD|第一阶段挂件在第三阶段作为手机挂饰的选项|关系与记忆如何影响选项',
            '不使用论文的发售年份或论文里的台词转录。'),
    _source('GUIDE', 'Steam 本体实机指南：Cove 的关系与存档',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=2353629588',
            'firsthand_gameplay_reference', '关系 Comfort 配置及可选的 Interest|选项并行、早阶段存档、免费回忆流程',
            '只用条件、菜单和实机流程，不抄指南的台词。'),
    _source('KYRA', 'Kyra 人物实玩记录：成年 Drive 电话称谓', _WIKI + 'Kyra',
            'firsthand_gameplay_reference', '成年 Drive 打电话条件下可选 Mom Three|Kyra 是 Cove 的妈妈',
            '只有选项实际出现时才询问，英文称谓附通俗中文解释。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        options = choices[offset:] + choices[:offset]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'text': text,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['OL275_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(options)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按当时画面上已开放的选项，或读这段时的偏好作答。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'ourlifepc275', '我们的生活：起点与永远', ['steam-1129190'],
    '《我们的生活：起点与永远》Steam Windows 免费本体和免费 Cove 尾声',
    [
        _slot(1, '挑这一段夏天先读哪件事', '记录玩家优先体验日常、看人际故事、找新场景还是玩小游戏。', [
            ('8 岁夏天第一次选记忆', '8 岁的记忆刚打开，只来得及读一段。你先点哪张？', 'PC DEV SPOT S1 DLC1',
             (('Shopping，想看看海边那条街', 'w'), ('Sandcastle，先和 Cove、Shiloh 一起去沙滩', 'r'), ('Fireflies，想看看晚上出门有什么好玩', 'i'))),
            ('13 岁夏天先读哪张', '13 岁的记忆还没选，这会儿你更想读哪段？', 'SPOT S2 DLC2',
             (('Wave，看看跟 Cove 一起下海是什么样', 'i'), ('Family，先看看 Lee 在打什么主意', 'r'), ('Road Trip，想跟着房车去红木公园', 'w'))),
            ('18 岁还没选郊游或赶集', '18 岁的记忆还没读完，农贸市场和公路旅行都在。先去哪里？', 'S3 DLC3 SPOT',
             (('Errands，逛逛市场，看摊上有什么', 'c'), ('Drive，想看看 Cove 和 Kyra 见面', 's'), ('选 Hang，想在海边见见老朋友', 'r'))),
        ]),
        _slot(2, '给人物留多少自己长大的空间', '比较跟随变化、维持既有设定与主动塑造。', [
            ('8 岁初遇后的 Comfort', '第一次见完 Cove，游戏让你选和他说话时有多自在。你怎么设？', 'DEV SPOT S1 GUIDE',
             (('Nervous，刚认识他，先慢慢熟起来', 'management_status_review'), ('Relaxed，当普通邻居相处', 'h'), ('Direct，想看看主动找他说话会怎样', 'i'))),
            ('第一次定主角和 Cove 的熟悉程度', '童年开场还要选对 Cove 的在意程度。你更想怎么开始？', 'S1 SPOT GUIDE',
             (('选 Fond，从愿意和新邻居交朋友写起', 'r'), ('选没那么在意，从普通邻居慢慢认识', 'w'))),
            ('13 岁 Cove 的性格设置', '过了五年，轮到决定 13 岁的 Cove 偏运动还是偏读书。你怎么设？', 'DEV S2 GUIDE',
             (('让游戏照前一段的相处来定', 's'), ('我选偏运动，想看他长成爱活动的样子', 'i'), ('我选偏读书，想看看这条变化', 'f'))),
        ]),
        _slot(3, '童年出门时要不要多留一会儿', '区分跟上伙伴、主动找小乐子和给自己留空间。', [
            ('购物街的街头魔术', 'Shopping 里有人在街头变魔术。Cove 还想往前走，你怎么选？', 'S1 VIDEO1',
             (('停下来，把这场魔术看完', 'w'), ('跟 Cove 继续走，先陪他办正事', 'g'))),
            ('Lizzie 组扮大人游戏', 'Grown Up 里天热得出不了门，Lizzie 提议扮大人。你会加入吗？', 'S1 VIDEO1',
             (('加入，给自己的大人角色挑个职业', 'i'), ('我自己玩一会儿，给他们留点空间', 'h'))),
            ('萤火虫散场前的滚坡比赛', 'Fireflies 快结束时，Lizzie 叫大家从山坡滚下去比赛。你想做什么？', 'S1',
             (('跟他们比一轮，看谁先到底', 'k'), ('留下当裁判，看他们怎么滚', 'management_status_review'))),
        ]),
        _slot(4, '13 岁时接不接熟人的邀请', '观察尝试新活动、保持边界和陪伴的优先级。', [
            ('Wave 的冲浪邀请', 'Wave 里 Cove 想和你一起冲浪。轮到选的时候，你怎么答？', 'S2 CG',
             (('一起去，平时少有机会跟他玩这个', 'i'), ('这次婉拒，按我喜欢的方式待在海边', 'h'))),
            ('邀请上房车阁楼的选项已出现', 'Road Trip 住在房车里。能邀请 Cove 上阁楼时，你会怎么选？', 'S2 CG',
             (('叫他上来，想和他待一会儿', 'r'), ('让阁楼留给自己歇一歇', 'h'))),
            ('Kyra 头一次带两人吃午饭', 'Kyra 第一次带你和 Cove 吃午饭，让你挑餐馆。你把决定给谁？', 'S2',
             (('我来挑，去中餐馆试试', 'i'), ('我来挑，想吃热带风味那家', 'a'), ('让 Kyra 或 Cove 决定，跟着他们走', 'r'))),
        ]),
        _slot(5, '用眼前的小事照顾谁', '比较把东西留给自己、留意别人的喜好以及主动加入相处。', [
            ('Errands 的市场软糖', 'Errands 里你自己逛到了软糖摊。想好买给谁了吗？', 'S3',
             (('给 Cove 单买一份，晚点再给他', 'r'), ('买一盒大家分，各种口味都挑点', 'c'), ('只给自己挑想吃的口味', 'a'), ('先不买，再逛逛别的摊', 'w'))),
            ('Charity 吃到自己的甜点', 'Charity 的晚宴上，可以让 Cove 尝尝你的甜点。你会分吗？', 'S3',
             (('分他尝一口，想知道他喜不喜欢', 'r'), ('自己慢慢吃，想把这个味道留给自己', 'h'))),
            ('Drive 中途休息出现换班选项', 'Drive 去看 Kyra 的路上停下来歇脚。游戏给了换你开的选项，你会接吗？', 'S3',
             (('接过来开一段，路还长，轮着来吧', 'y'), ('让 Cove 继续，我在副驾驶听电台', 'h'))),
        ]),
        _slot(6, '相处久了，称呼和旧事要不要说出口', '比较主动开口、顺着人物相处和给旧事留一点余地。', [
            ('Sandcastle 里第一次可以讲那二十美元', 'Sandcastle 散场后，可以告诉 Cove 他爸曾拿出 20 美元请你陪他玩。说吗？', 'S1 CG',
             (('现在告诉他，想听他自己怎么看', 'r'), ('等以后有更合适的话头再说', 'management_status_review'))),
            ('Dinner 上菜前谈 Cove 的鱼', 'Dinner 还没上菜，Cove 给你看他养的鱼。可以取名时，你会怎么做？', 'S2',
             (('给其中一条起个我记得住的名字', 'b'), ('先看看鱼，名字留给 Cove', 'r'))),
            ('成年 Drive 的 Mom Three 称呼', 'Drive 接通 Kyra 的电话，画面上有「三妈」的称呼选项。你会怎么叫？', 'S3 KYRA',
             (('用「三妈」，和她开个亲近的小玩笑', 'i'), ('还是叫 Kyra，这样说起来顺口', 'h'))),
        ]),
        _slot(7, '选择之外，怎么读眼前这段', '区分确认前情、顺着节奏和给选择留一个回看点。', [
            ('Talks 里回去核对 Cove 的话', 'Talks 里 Cove 从窗边进来聊天，你刚漏了一句。怎么继续？', 'S3 UI',
             (('打开 LOG 往上找一下，补齐再读', 'p'), ('继续往下读，看接下来怎么说', 's'))),
            ('周年晚餐把阅读放慢或设自动', '23 岁尾声里 Noelani 开始致词。你会怎么读这一段？', 'FREE4 S4 UI',
             (('自己一行行点，想停哪儿就停哪儿', 'h'), ('打开 AUTO，跟着一句接一句读下去', 's'))),
            ('13 岁选记忆前的分岔存档', '13 岁回忆页上还有 Growing 和 Family。想以后试别的顺序，你现在怎么办？', 'S2 UI GUIDE',
             (('先另存一份，之后读档试另一种顺序', 'p'), ('就选眼下想看的，跟这一次的顺序走', 'w'))),
        ]),
        _slot(8, '给日常安排点小花样', '比较手动塑造、自然延续和把选择交给同伴。', [
            ('自己的沙堡比别人先做完', 'Sandcastle 里你的沙堡比另外两座先完工。还可以装饰，你会怎么做？', 'S1',
             (('给它再添点装饰，做得像我想的样子', 'b'), ('这样就够了，看看另外两位做了什么', 'r'))),
            ('Lee 约你准备家庭节目', 'Family 里 Lee 想给家人唱歌。还在商量节目时，你会提议什么？', 'S2 SING',
             (('和她一起唱，两个人唱才好玩', 'i'), ('让她唱，我给她弹伴奏', 'r'), ('今天不排节目，陪她再聊会儿', 'h'))),
            ('18 岁拿旧钥匙扣装饰手机', '18 岁设手机挂饰，画面上有童年在海边店里选的钥匙扣。你还用它吗？', 'S1 S3 UI',
             (('挂回去，看见它就想起 Shopping 那天', 'p'), ('换个挂饰，让现在的手机有点新样子', 'a'))),
        ]),
        _slot(9, '最容易让你记住的画面', '比较情境里的景色、关系和人物成长记忆。', [
            ('Long Day 山坡上的看云', 'Long Day 到了山坡看云那段。你最记得什么？', 'S1 VIDEO1 CG',
             (('太阳落下去，山坡安静了下来', 'a'), ('绷着的几个人终于坐下来，什么也不用赶', 'h'), ('Cove 从难受慢慢回到大家身边', 'r'))),
            ('Hang 的可丽饼摊边 Terry 伸手', 'Hang 里可丽饼点了好几种料，Terry 伸手跟你击掌。你喜欢这一幕的哪一点？', 'S3 DLC3',
             (('能一本正经地回他一个火鸡手势', 'i'), ('点个可丽饼也能被朋友捧个场', 'r'))),
            ('23 岁时 Cove 来敲车窗', '23 岁回来，Cove 已经走到车边敲窗。你更想留住哪点？', 'FREE4 S4 CG',
             (('隔了几年，他还是急着第一个来打招呼', 'r'), ('一回到熟悉的街口，童年的开场又想起来了', 'p'))),
        ]),
        _slot(10, '照片或插画能留住什么', '识别图像收藏、理解前情和跟着故事走的偏好。', [
            ('画廊里已解锁的冲浪插图', '已经有 Wave 的冲浪插图，也留着那段开头的存档。你想怎么回看？', 'S2 CG UI',
             (('画廊里看看一起下海的画面就够了', 'a'), ('读旧档，从 Cove 开口约冲浪那段重新看', 's'), ('载入旧档，试一次拒绝邀请的读法', 'f'))),
            ('一家人早餐时聊到 Cove 小时候', '23 岁回来吃早饭，Kyra 提议大家看 Cove 的婴儿照。你读这段最想知道什么？', 'S4 FREE4',
             (('从照片里找 Cove 小时候的样子', 'c'), ('听 Kyra 怎么讲这一家人以前的事', 's'), ('留意 Cove 被当众提起小时候的反应', 'r'))),
            ('街头魔术后拿到海豚气球', 'Shopping 的魔术看完，魔术师送了海豚气球。这段你为什么会记得？', 'S1 VIDEO1',
             (('本来只是去买东西，路上碰见节目挺意外', 'w'), ('Cove 本来走了，后来回来陪我看', 'r'), ('气球像个小纪念品，一看就想到那条街', 'c'))),
        ]),
        _slot(11, '成长后听到不同人的那一面', '比较关注人物感受、家庭经过或角色自己怎样表达。', [
            ('第一次设置成长后的代词', '过了五年，又能改主角的名字和代词。你当时最看重哪一点？', 'DEV PC S2 UI PRON',
             (('按这个年纪的角色来选，想让变化写进故事', 'r'), ('沿用原来那个，看熟悉的角色继续长大', 's'), ('试没用过的设定，看看后面有哪些文字响应', 'f'))),
            ('Dinner 走进 Holden 家发现两位大人都在', 'Dinner 里 Kyra 来开门，Cliff 在做饭。你更想留意哪边？', 'S2',
             (('看 Cove 在爸妈都在的时候有多自在', 'r'), ('听两位大人怎么一起张罗晚餐', 's'))),
            ('13 岁夏末看 Kyra 上出租车', '13 岁的夏天结束，Kyra 要坐车离开。你看这段最在意哪一点？', 'S2',
             (('Cove 和妈妈分别时会说些什么', 'r'), ('人一走，这个夏天也真结束了', 's'), ('他们送别时那些没开口的小动作', 'a'))),
        ]),
        _slot(12, '夏天结束后什么值得带走', '测量对收束、陪伴或者前后对照的偏好。', [
            ('第一次给新邻居看自己的房间', '8 岁时第一次请 Cove 进房间，游戏可以展示海边收藏。你最喜欢哪点？', 'S1',
             (('把自己捡的东西一件件拿出来看', 'c'), ('拿这些东西和刚认识的 Cove 找话聊', 'r'), ('看角色的房间终于有了我熟悉的样子', 'b'))),
            ('十八岁在海边做 ORCA 志愿活动', '加入 ORCA 后，Charity 开头是和 Cove 在沙滩做志愿活动。你最喜欢这段什么？', 'S3',
             (('能跟 Cove 一起做点对镇上有用的事', 'r'), ('捡完一片能看到变化，事情做得很踏实', 'g'), ('平时来玩的海滩，这一次看到的是另一面', 'w'))),
            ('23 岁离开前到海边等日出', '离开小镇那天，你和 Cove 回海边等日出。什么让你想在这一幕多待一会儿？', 'FREE4 S4',
             (('只想看看天慢慢亮起来', 'a'), ('和 Cove 一起待着，就像过去每个夏天', 'r'), ('读到这里，好几段童年的小事都串起来了', 'p'))),
        ]),
    ],
    notes=(
        '阶段一至三均为五条免费记忆，阶段四使用 2021 年加入的免费 Cove 尾声。',
        '条件选项在题干明示，画廊限已取得插图，回玩剧情以已有存档为前提。',
        '题目围绕成长的日常、友情和家庭。',
    ),
)]
