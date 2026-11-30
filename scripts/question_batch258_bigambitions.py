"""Big Ambitions (Steam 1331550), released PC edition."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {
        **source('BA258_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source('PC', 'Steam 中文商店：Big Ambitions 正式 PC 发行',
            'https://store.steampowered.com/app/1331550/Big_Ambitions/?l=schinese', 'official_product',
            'App 1331550、Windows 和 macOS、Hovgaard Games|中文界面、店铺和办公室、进口及仓储、食物和休息',
            '商店中文界面仍保留英语正式题名。问单人游戏内选择。'),
    _source('NAME', 'IGN 中文预告：《雄心壮志》1.0 正式版',
            'https://www.bilibili.com/video/BV1ru8Y6gE7o/', 'localized_title_reference',
            '中文社区用《雄心壮志》指 Big Ambitions|画面与说明对应 PC 正式版',
            '只用于通称和版本核对。'),
    _source('RELEASE', 'Hovgaard Games：Big Ambitions 1.0 完整发行',
            'https://steamcommunity.com/games/1331550/announcements/detail/716786116904093573', 'developer_announcement',
            '2026 年 8 月正式版、汉普顿、住宅和家具、休闲小游戏',
            '与正式商店和 1.0 补丁交叉核对正式版功能。'),
    _source('SYSTEMS', 'Hovgaard Games：1.0 新功能及详细变更',
            'https://steamcommunity.com/app/1331550/announcements/?l=tchinese', 'developer_patch_notes',
            '1.0 段落列获准的汉普顿住宅和活动、打砖块、饥饿和精力|定价经理、班表筛选、设备产能可见|采购与物流清单可排序、库存与纸袋、MyEmployees 与 BizMan',
            '用已开放菜单与已拥有设施的情境。税率、时刻、未来 DLC 不入题。'),
    _source('ORDERS', 'Hovgaard Games：进货、加急和店铺蓝图实装',
            'https://steamcommunity.com/games/1331550/announcements/detail/539982509474059565', 'developer_patch_notes',
            '批发商补货与进口商各自供应目录|常规计划与加急单、可切换智能配送|主菜单蓝图编辑和安装商预览',
            '相关功能与 1.0 补丁或游戏内帮助交叉。用页面确实给出加急时才出题。'),
    _source('WORKSHOP', 'Hovgaard Games：布局蓝图、员工与新增店铺经营',
            'https://steamcommunity.com/games/1331550/announcements/detail/679623809418921532', 'developer_patch_notes',
            '可按游戏版本筛蓝图|安装公司有零售模板|调班影响员工时数|健身房可售罐装饮品',
            '只问现行正常布局、营业时段与普通存档。'),
    _source('INDUSTRY', 'Hovgaard Games：工厂改进、港口和咖啡店',
            'https://steamcommunity.com/games/1331550/announcements/detail/530998049864941578', 'developer_patch_notes',
            '工厂输入、产线、工人技能和产出|工业咖啡机按机器设咖啡或茶|进口港口、车辆订单可送仓库',
            '只问已可用的生产和采购接口，不引用早期速度、原料数量和容量。'),
    _source('CAPACITY', 'Hovgaard 开发者说明：设备容量与 BizMan 经营分析',
            'https://steamcommunity.com/app/1331550/discussions/0/4358995300679138172/', 'developer_faq',
            '设备的额定容量可查，BizMan Insights 显示店铺当前接待能力',
            '不用讨论举例中的具体数值，和 1.0 游戏内说明交叉。'),
    _source('GIFT', '正式版游戏内帮助转录：礼品店',
            'https://bigcopilot.com/wiki/businesstypes-giftshop/', 'in_game_help_transcription',
            '购物篮、收银、礼品陈列与供货|普通礼品、雨伞和其他可售货品',
            '使用转录的游戏内项目。题面以库存和货架已经可用为前提。'),
    _source('CUSTOMER', '正式版游戏内帮助转录：满意度、清洁、价格及店内设计',
            'https://bigcopilot.com/wiki/building-customerdemands/', 'in_game_help_transcription',
            'BizMan 经营分析有满意度、价格与服务|清洁站、自行打扫或安排员工|音乐、座位、地板与墙面|MyEmployees 可训练与查诉求',
            '只依据游戏内反馈与模拟内选择。'),
    _source('LOG', '正式版游戏内帮助转录：物流经理与配送线路',
            'https://bigcopilot.com/wiki/skill-logisticsmanager/', 'in_game_help_transcription',
            '总部电脑工位|经理管理一个仓库或工厂|向门店配货，技能影响配送地点上限',
            '门店发货由仓库线路承担。只问正常分配及调整现有地点。'),
    _source('FACTORY', '正式版游戏内帮助转录：工厂原料、产线、工位',
            'https://bigcopilot.com/wiki/businesstypes-factory/', 'in_game_help_transcription',
            '仓储建筑开设工厂、消耗进货原料生产、为生产线与物流配人手',
            '只问游戏内已列出的原料、设备和工作设置。'),
    _source('PLAY', 'PC 正式版实玩：首店、班表、地图和商圈',
            'https://big-ambitions.com/wiki/guides/big-ambitions-guide', 'firsthand_gameplay_reference',
            '开店流程含租约、必需家具、便宜货与纸袋、排班及经营分析|市场调查工具和门店运营',
            '只复核实玩可见的动作和界面，避开其固定建议、模板与最佳经营数值。'),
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
            'source_ids': ['BA258_' + key for key in references.split()],
            'modes': [],
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'options': [
                {'id': identifier, 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for identifier, (label, signal) in zip('ABCD', options)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '只解释游戏内的经营、布置和生活偏好。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


QUESTIONS = [
    _slot(1, '第一家礼品店', '观察是先开张、核对缺口，还是先做出店铺的样子。', [
        ('有礼品也有纸袋', '第一家礼品店，购物篮、收银台、礼品和纸袋都放好了。现在能开门，你会先做什么？', 'PC GIFT PLAY', (
            ('照现在的样子开门，先看第一天的客流', 'f'), ('留半天重摆入口和货架，布置顺眼再开', 'a'), ('再数一遍库存，开门前把补货也排好', 'y'))),
        ('礼品陈列不够', 'BizMan 显示拖住接待量的是礼品陈列。你还有一笔预算，先买货架还是先缓缓？', 'CAPACITY GIFT PLAY', (
            ('添对应的礼品货架，把这一项补上', 'y'), ('照原样开一天，看现在的货架够不够卖', 'f'), ('先攒下这笔钱，维持当前店面规模', 'g'))),
        ('招牌和第一批货', '租下第一间铺子，过两天才开门。你会拿今天去领第一批货，还是先把招牌做出来？', 'PC GIFT NAME', (
            ('先拿货，留出时间摆货和确认纸袋', 'y'), ('先做出喜欢的招牌，明天再进货', 'a'))),
    ]),
    _slot(2, '营业时间与人手', '观察习惯自己顶班、调整营业节奏，还是交给员工。', [
        ('周六第一班空着', '礼品店周六早班空着，你自己有空，也能改营业时间。你会怎么排？', 'SYSTEMS WORKSHOP PLAY', (
            ('自己来站早班，顺便看看周六有多少客人', 'f'), ('这次晚些开门，按有人的时段排', 'y'), ('留着早班，先到招聘名单找能来的人', 'g'))),
        ('清洁评分掉了', '店里有清洁站，但 BizMan 的清洁分掉了。离下次开门还有一会儿，你怎么办？', 'CUSTOMER PLAY', (
            ('自己拿清洁工具，在开门前扫一遍', 'stated_objective_progress'), ('给清洁员补个班，把这项活排进日程', 'y'), ('先看顾客多的时段，再定哪天添清洁班', 'management_status_review'))),
        ('员工想要培训', 'MyEmployees 里有个店员想培训，但他的班还排得满。你会先怎么调？', 'CUSTOMER SYSTEMS WORKSHOP', (
            ('挪开一班留出培训时间，自己顶上', 'g'), ('先把其他人的班表理顺，再给他安排培训', 'y'), ('先保持这周班表，下周再给他留时间', 't'))),
    ]),
    _slot(3, '补货能等多久', '区分临时跑一趟、按计划处理或者调整一时的可售商品。', [
        ('星期一还没到', '便宜礼品快空了，常规送货还要等。订单页有加急，批发商也有现货。你怎么补？', 'ORDERS GIFT PLAY', (
            ('亲自跑批发商，先搬点回来顶今天', 'stated_objective_progress'), ('加急，明天让货送来，今天先做别的事', 'y'), ('先卖手里剩下的，让常规送货接上', 'g'))),
        ('两个收银台的纸袋', '两台收银机的纸袋都快用完了，店里的储物架还有一箱。你会怎么安排？', 'SYSTEMS GIFT', (
            ('照常开门，看看这箱够不够一整天', 'f'), ('安排照常营业，把纸袋加进下次进货单', 'y'), ('先只排一个收银位，等下一次货到再开两台', 'g'))),
        ('补货面板里的智能配送', '你已经设好批发订单，智能配送也能打开。下次是商圈里客流不太稳定的一周，你怎么设？', 'ORDERS GIFT', (
            ('开着智能配送，观察周末后缺了什么', 'f'), ('先自己定个量，按上周卖出的数补', 'y'), ('维持原单，等多有几天记录再改', 'g'))),
    ]),
    _slot(4, '选街区与看反馈', '观察开店或改价前偏重商圈面板、走访，还是照熟悉做法开。', [
        ('在两个区之间选', 'MarketInsider 里两处街区都能做咖啡店，一边需求高，另一边同行少。你会先去哪儿？', 'PC SYSTEMS PLAY', (
            ('往需求高的区看，先找有合适租金的店', 'g'), ('去同行少的区逛，想试试那里的人流', 'w'), ('先把地图上的铺面租金和客流放一起比', 'compare_management_options'))),
        ('客流和位置不一样', '在 Voogle Maps 上看了两间铺子。一间靠住处，另一间店前人流高。你先去看哪间？', 'PC SYSTEMS PLAY', (
            ('先看离住处近的，方便自己补货和顶班', 'h'), ('先看人流高的，想开张后试一试客量', 'f'), ('再看 MarketInsider 里这一行的需求', 'game_reference_first'))),
        ('改价之后第一天', '你刚调过店里雨伞价格，BizMan 的价格满意度变了，但还只有一天数据。下一步呢？', 'GIFT CAPACITY CUSTOMER', (
            ('多跑几个营业日，看反馈会不会稳住', 't'), ('用原价跑一两个相似时段作比较', 'f'), ('先看看同街区的价位，再定怎么调回来', 'compare_management_options'))),
    ]),
    _slot(5, '总部、采购与物流', '比较短时亲自处理和调整自动线路的倾向。', [
        ('仓库足，店铺空', '仓库明明还有货，店里快空了。总部的采购员和物流经理都在，你先查什么？', 'PC SYSTEMS LOG', (
            ('先看物流经理是否给这家店排了货', 'management_status_review'), ('先看仓库这批货能不能分给其他也缺货的店', 'y'), ('自己先搬一批到店里，送货安排等会儿再查', 'stated_objective_progress'))),
        ('配送清单只能先照顾一头', '两家店都缺货，物流清单里能调顺序。你希望这趟先送到哪家？', 'SYSTEMS LOG', (
            ('先送已经断货的那家，让它恢复营业', 'stated_objective_progress'), ('先送销量更大的那家，看看周转能否稳住', 'y'), ('先照原顺序跑一次，查哪家其实还能等', 'f'))),
        ('头一次进口', '总部的采购工位刚布置好，港口列表上有想进的货。下第一单时，你想怎么做？', 'PC SYSTEMS ORDERS LOG', (
            ('先少进一款，确认仓库到门店整条线', 'f'), ('按几家店要的品种一次把常用货排好', 'y'), ('今天照常从批发商取货，先熟悉采购面板', 'game_reference_first'))),
    ]),
    _slot(6, '产线、货架与产出', '观察偏好加人、补输入还是先用小规模验证。', [
        ('工厂停了一段', '工厂有一条线用了几天，今天显示没产出。你会先到哪儿看？', 'INDUSTRY FACTORY', (
            ('看工位有没有排人、原料够不够', 'management_status_review'), ('去厂里看线上的机器和货架还有哪些在用', 'y'), ('开一段人手和料都够的小班次，盯一次产出', 'f'))),
        ('厂里首批新货', '新配方想试，老产线需求仍在。你有原料试一批，但空闲机器不多。怎么排？', 'SYSTEMS INDUSTRY FACTORY', (
            ('先维持老货发货，新配方空下来再试', 'g'), ('用一班试新配方，先看出货量再扩', 'f'), ('把一套机器留给试产，分开记录两边', 'y'))),
        ('咖啡店想加一台机器', '店里目前只卖咖啡。再添一台工业咖啡机也能卖茶，你想怎么安排？', 'CAPACITY INDUSTRY', (
            ('加一台继续卖咖啡，先补现有的接待量', 'y'), ('用新的一台专卖茶，跑几天看看销量', 'f'), ('先看设备容量与缺货记录，再决定买不买', 'management_status_review'))),
    ]),
    _slot(7, '店里的布置', '区分复用现成方案、实际做出个人风格和先预览比较。', [
        ('第二间铺子要开', '新铺的尺寸有现成安装蓝图，你手上也有上一家店的设计。你先做哪步？', 'ORDERS WORKSHOP PC', (
            ('在安装商那里预览旧方案，能复用就沿用', 'y'), ('先套一份现成蓝图，把开店时间留给备货', 'stated_objective_progress'), ('开蓝图编辑器，按新铺尺寸再布一遍', 'a'))),
        ('顾客抱怨店面', '礼品店客流还好，BizMan 却提示内装不满意。你今晚留店的话，先改哪里？', 'CUSTOMER CAPACITY', (
            ('先换顾客一进门就能看到的墙面和地板', 'a'), ('只改评分提示最明显的那项，明天再看', 'f'), ('先选能和另一家店通用的店内样式', 'y'))),
        ('咖啡客人没地方坐', '咖啡店有些顾客在反馈里提到座位。空地只够加一组，你会怎么摆？', 'INDUSTRY CUSTOMER', (
            ('靠窗摆一组，想让店有点人坐下来喝的感觉', 'a'), ('放到原座位附近，整出一块容易看懂的座区', 'y'), ('先放一组试试，接下来只盯座位反馈', 'f'))),
    ]),
    _slot(8, '纽约的一天怎么过', '观察一段游戏内空闲留给角色休息、继续推进还是去别处走走。', [
        ('开业前订的货还没来', '订的家具还要一阵才送到，你回到公寓，有电脑也有食物。你现在做什么？', 'PC SYSTEMS RELEASE', (
            ('玩几局电脑上的打砖块，等送货时间', 't'), ('先吃点东西，顺便休息一下', 'h'), ('再去街上看一眼没逛过的铺面', 'w'))),
        ('精力低了，车里有货', '角色已经饿了，车里还放着要带去店里的纸袋。店里剩下的够用一会儿，你怎么走？', 'PC SYSTEMS GIFT', (
            ('先在附近买点吃的，再继续开过去', 'h'), ('先把这批纸袋送进店里，送完回家吃', 'stated_objective_progress'), ('先回公寓吃饭休息，把补货留到明天', 'g'))),
        ('汉普顿周末', '你在汉普顿已经有房，下午想放一会儿假。球场和小商业街都去得成，你选哪儿？', 'RELEASE SYSTEMS', (
            ('去高尔夫练习场，打几球试着多得分', 't'), ('去网球场，对打一局再走', 'k'), ('去商业街看看还没逛过的铺面', 'w'))),
    ]),
    _slot(9, '开张后第一次松口气', '回顾玩家最想保留的首店体验。', [
        ('第一个人拿着礼品结账', '还记得第一位客人在礼品店结账吗？当时更容易让你开心的是哪一点？', 'PC GIFT PLAY', (
            ('第一排货和收银总算在同一天用上了', 'y'), ('自己挑出来的陈列看着终于像间店', 'a'), ('从第一单开始，钱袋终于慢慢变厚', 'g'))),
        ('第一次不用自己上班', '第一次店里有人替你守收银台。腾出这半天后，最舒服的是什么？', 'SYSTEMS WORKSHOP PLAY', (
            ('路上不用再盯着营业时间，店照样开', 'y'), ('终于能慢慢逛几个没去过的区', 'w'), ('腾出时间去住处休息，感觉开始有生活了', 'h'))),
        ('一家店已经开了许多天', '回看 BizMan 中已经开了很多天的店，什么最能让你想起刚接手时的样子？', 'PC CAPACITY CUSTOMER', (
            ('走进去还能看见最早那面墙的颜色', 'a'), ('现在能接待更多客人，想起当时只摆了一排货', 'g'), ('记得从自己收银到第一次排上完整班表', 'y'))),
    ]),
    _slot(10, '在城里想成为什么样的人', '区分日常住得舒服、给角色定形象与在街区进行探索。', [
        ('刚搬进第一间公寓', '第一间公寓剩的位置有限。现在回想，哪件添置最能让你觉得住下来了？', 'PC SYSTEMS', (
            ('冰箱装进平时吃的东西，回家不用再跑一趟', 'h'), ('把桌子和电脑摆成自己喜欢的样子', 'a'), ('先把睡觉和吃饭的东西放到最顺手的地方', 'y'))),
        ('换到汉普顿之后', '买到汉普顿的住处以后，哪段闲下来做的事最值得记住？', 'RELEASE SYSTEMS', (
            ('第一次试着把高尔夫球打进靶区', 't'), ('慢慢换家具，把新家住成自己的样子', 'a'), ('在商店街继续找还能开的店面', 'w'))),
        ('夜里走回去的那段路', '关店回家那段路走了很多遍。你什么时候更容易觉得这角色真在纽约过日子？', 'PC SYSTEMS', (
            ('按熟悉路线买点吃的，再回去歇着', 'h'), ('换条街走走，开始认得沿途的门面', 'w'), ('路过店门口再看一眼自己做的招牌', 'r'))),
    ]),
    _slot(11, '经营时最上心的细节', '回顾玩家重复玩下去时更偏好整理、实验还是内部设计。', [
        ('第一趟从仓库送到店', '第一次看到仓库按物流经理的清单给门店送到货，你最想接着做什么？', 'PC SYSTEMS LOG', (
            ('把其他门店也接进去，少跑几个手动来回', 'y'), ('只改一个门店的优先级，看看变化多大', 'f'), ('先回店把货架摆整齐，看看补完是什么样', 'a'))),
        ('店里换过一次背景音乐', '装修结束，给店里试了一种新的背景音乐。哪个细节最容易让你决定留它？', 'CUSTOMER RELEASE', (
            ('一进门就觉得和店里的颜色、货架很搭', 'a'), ('想让这个店一直有自己听得出来的风格', 'r'), ('多开几天后，顾客整体反馈也没掉', 'f'))),
        ('下一家店还是原来的行业', '再开一家同类店时，哪件事最值得重做一遍？', 'PC WORKSHOP CUSTOMER', (
            ('把最顺手的布置留成蓝图再装一次', 'y'), ('用另一种门面和家具，让新店有自己的样子', 'a'), ('放在不同街区，比较相同店型的客流', 'f'))),
    ]),
    _slot(12, '收工前还想留下一件事', '观察一段经营结束时最认可哪类收获。', [
        ('常路过的一间铺面', '第一次有钱租下之前常路过的铺面，什么更让你觉得这段经营有了进展？', 'PC NAME PLAY', (
            ('总算攒到能做下一家店的起步钱', 'g'), ('开始能把这里布置得和脑子里想的一样', 'a'), ('终于可以在另一块没做过生意的街区试手', 'w'))),
        ('角色有个完整的休息日', '店在营业，班表不用再改。游戏里终于空出一整天，你希望拿它来做什么？', 'SYSTEMS WORKSHOP RELEASE', (
            ('在住处吃点东西，玩会儿打砖块', 'h'), ('去一家没去过的夜店，进去跳一会儿', 'w'), ('给新店再设计一套陈列蓝图', 'a'))),
        ('第一批自己厂里做的货', '仓库收到了第一批自家厂生产的货。这段经营你最愿记住哪个瞬间？', 'INDUSTRY FACTORY LOG', (
            ('原料、工位到门店这一条终于都能接上', 'y'), ('改完排班后，产出的变化能看见了', 'f'), ('店里终于有之前没上过的新货可卖', 'g'))),
    ]),
]


PACKS = [pack('bigambitionspc258', '雄心壮志（Big Ambitions）', ['steam-1331550'],
              'Steam PC Big Ambitions 正式 1.0 单人本体', QUESTIONS, notes=(
                  '12 道主场景各有两道独立替代题。正式版包含汉普顿及小游戏，早期店面题可独立替换。',
                  '沿用 Steam 英文名，并记录中文玩家通称“雄心壮志”。',
                  '题面依据已解锁的角色活动、仓库与运输菜单。未使用现实经营建议。',
              ))]
PACKS[0]['author_review'] = 'source_checked_and_editorially_revised'
