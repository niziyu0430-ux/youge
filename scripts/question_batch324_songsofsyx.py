from question_authoring import SIGNALS, pack


PREFIX = 'SYX1162750'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Gamatron AB 简中商店《希克斯之歌》', 'https://store.steampowered.com/app/1162750/Songs_of_Syx/?l=schinese', 'developer', '梦想城市、族群、资源，Windows 原生和抢先体验。', '只用正式抢先体验本体，排除体验版。'),
    reference('BUILD', 'Steam Windows public 23998889', 'https://steamdb.info/app/1162750/depots/', 'store_build_history', '2026-07-01 公开构建。', '核当日仍在 public 的 V71 分支。'),
    reference('V71', 'Gamatron 官方 V71 说明', 'https://store.steampowered.com/news/app/1162750/view/529882384083977658', 'developer', '家庭树、托儿所取代旧育儿室、教育加成和研究耗材变化。', '仅实际游戏界面、教育和经营。'),
    reference('LOG', 'Gamatron V71 仓储与用工观察', 'https://steamcommunity.com/app/1162750/allnews/?l=english', 'developer', '仓库用工优先、维护、库存衰减、取货指令与计数；V71 正式记录。', '只引用对现有存档的观察，不用未发布改动。'),
    reference('START', 'V71 可交叉核对的开局实录', 'https://songsofsyx.wiki.gg/wiki/Beginner%27s_Guide_-_Emir', 'firsthand_gameplay', '随机世界、王座、命名旗帜、土壤、箱位指定和仓库自动雇工。', '任何旧数值不入题。'),
    reference('SPECIES', '本体六个开局族群记录', 'https://songsofsyx.wiki.gg/wiki/Species', 'firsthand_gameplay', '人类、擅农 Cretonian、果园 Tilapi、善采矿 Garthimi 与 Dondorian 等。', '种族指游戏虚构族群，英文名为索引名称。'),
    reference('CLIMATE', '本体气候和地形', 'https://songsofsyx.wiki.gg/wiki/Climate', 'firsthand_gameplay', '寒冷、温带、炎热与族群偏好，取暖和井的面板。', '只讨论游戏世界。'),
    reference('FARM', 'V71 农田、土壤与果园', 'https://songsofsyx.wiki.gg/wiki/Farming', 'firsthand_gameplay', '肥力和湿度、果树与直接种果物、季节收成。', '只问游戏操作和偏好，避免农业现实建议。'),
    reference('FISH', 'V71 渔场选址与提示', 'https://songsofsyx.wiki.gg/wiki/Fishery', 'firsthand_gameplay', '岸边渔场、可用的捕鱼格、储存和产出面板。', '不使用可能变动的精确数值。'),
    reference('STORE', 'V71 仓库和搬运设施', 'https://songsofsyx.wiki.gg/wiki/Logistics', 'firsthand_gameplay', '仓库各货格、单品搬运点、收发站和仓储衰减。', '只用定性差别。'),
    reference('FOOD', 'V71 食品摊、自动雇工与食物偏好', 'https://songsofsyx.wiki.gg/wiki/Food_Stall', 'firsthand_gameplay', '食物摊服务、Cretonian 面包或水果与 Dondorian 鱼、蘑菇偏好。', '只引用明确列出的游戏偏好。'),
    reference('TECH', 'V71 技术树投入和维护', 'https://songsofsyx.wiki.gg/wiki/Technology', 'firsthand_gameplay', '创新、知识、行政点各有来源；撤销、点数维护、学校。', '不引用具体衰减值。'),
    reference('LIB', 'V71 图书馆的皮革与研究岗位', 'https://songsofsyx.wiki.gg/wiki/Library', 'firsthand_gameplay', '图书馆需持续有人，皮革可选加成，人类擅长。', '不使用旧版纸张要求。'),
    reference('LAB', 'V71 实验室的可选黏土', 'https://songsofsyx.wiki.gg/wiki/Laboratory', 'firsthand_gameplay', '实验室维护创新，V71 可选黏土提高游戏产出。', '不设置固定倍率或科技解法。'),
    reference('HOME', 'V71 三类住处和扩容', 'https://songsofsyx.wiki.gg/wiki/House', 'firsthand_gameplay', '公寓、民居、长屋及地下室或二层扩容。', '只问布局、房型与游戏可用空间。'),
    reference('DAY', 'V71 托儿所', 'https://songsofsyx.wiki.gg/wiki/Daycare', 'firsthand_gameplay', '新版托儿所接替育儿室、游戏中的收托体验。', '只用游戏已实装的家庭页和设施。'),
    reference('TRADE', 'V71 进口、出口和协议', 'https://songsofsyx.wiki.gg/wiki/Trade', 'firsthand_gameplay', '贸易协议、单次交易与进出口设施；按商品观察游戏价格。', '只问游戏数值和界面。'),
]


SLOTS = [
    ('从哪块地开城', '用开局地点、湿度与地表承载真实的选址取舍。', [
        ('挑首都地块时，一处靠河、土壤湿，另一处靠海、渔场格多。你开哪张图？', 'STEAM BUILD START FARM FISH',
         [('靠河，想从一块块田慢慢做起来', 'g'), ('靠海，想先看看水边能怎么建', 'w')]),
        ('开局王座还没放。你把它放在河边常走的位置，还是留出湿润河岸给以后种植？', 'START FARM',
         [('放河边，我想先看自己布的城中心', 'a'), ('给农田留位置，我想先把城的生产接起来', 'y')]),
        ('生成地图后，温带森林和北边的寒地都能落城。你用温带开熟悉的城，还是挑寒地从头适应？', 'START CLIMATE',
         [('留温带，先做原来就想建的那套镇子', 'h'), ('去寒地，想看看换气候后哪些设施会变', 'w')]),
    ]),
    ('开局族群与工作怎么选', '以可玩族群、大工种和服务偏好为实际前提。', [
        ('新档可以选擅种植的 Cretonian 或擅研究的人类。你更想先从哪一族开？', 'SPECIES START LIB',
         [('选 Cretonian，想把一季季的收成养起来', 'g'), ('选人类，想看看知识点能先开哪些楼', 'p')]),
        ('有 Tilapi 的城市能添果园，手头也有现成的果蔬农田。你先开果园，还是先扩旧田？', 'SPECIES FARM',
         [('开果园，愿意等果树长到有产出', 'g'), ('扩旧田，想把已稳定的东西接着做', 'y')]),
        ('Dondorian 居民爱蘑菇也爱鱼。你给食品摊先增加蘑菇供应，还是把河边的捕鱼做大？', 'FOOD SPECIES FARM FISH',
         [('先补蘑菇，想让这一轮摊上多样东西可选', 'h'), ('扩渔场，想把这城水边的产业养起来', 'y')]),
    ]),
    ('仓库这一格怎么分', '用货格、设施和工作安排比较整理与持续供给。', [
        ('收成到了，仓库箱格不够同时多放水果和蔬菜。你给一种划专仓，还是在现有仓里调两边比例？', 'STORE START LOG',
         [('划专仓，以后找哪类食物一眼就知道', 'y'), ('调两边比例，先拿这座仓试一季', 'i')]),
        ('新工地只缺木材。你在旁边放只取木材的搬运点，还是另起一座能收多种货的仓？', 'STORE LOG',
         [('先放搬运点，手头这个工程就缺这一样', 'q'), ('建仓库，想让后面这片地方也能用上', 'y')]),
        ('仓库可以用自动雇工，也能手动限人数。人手一紧，你先让仓库自己补，还是手动固定人数？', 'LOG START STORE',
         [('先自动，我想看需求变了它会怎么排人', 'f'), ('先手动，这一轮想把用工名额弄清楚', 'y')]),
    ]),
    ('新一季食物先靠什么', '用季节、渔场、果树和食品摊的真选择。', [
        ('这一季快收田了，渔场还能一直产鱼。你先把仓位腾给这次收成，还是准备好鱼的专用箱？', 'FARM FISH STORE',
         [('留给收成，一年等这一回想先接住', 'q'), ('先做鱼箱，想留好每天都会进来的货位', 'y')]),
        ('新开食品摊时，城里既有水果又有面包。你先让摊上品种齐些，还是集中供得最稳的那一种？', 'FOOD STORE',
         [('尽量供齐，想看看居民会选哪一份', 'o'), ('先稳住一种，我想看它能不能持续供上', 'y')]),
        ('准备放第二个食品摊。你先照顾新建的住宅区，还是在旧仓库旁再开一个？', 'FOOD START HOME',
         [('靠新住宅，想让刚搬来的人也能就近吃饭', 'o'), ('靠旧仓库，想让现成的运输先用起来', 'y')]),
    ]),
    ('知识不可能攒完就走', '用持续维护、可选耗材和科技撤回观察成长方式。', [
        ('图书馆人手少了，知识点在往下掉。你先补管理员，还是撤回暂时用不到的一项技术？', 'V71 TECH LIB',
         [('先补人，已经开出来的东西想保住', 'g'), ('先撤一项，想给现在确实会用的留空间', 'y')]),
        ('实验室能用黏土加快创新。你给它供一批黏土，还是保住库存先按平常速度做？', 'V71 LAB TECH',
         [('加一点黏土，我想马上看创新涨多少', 'f'), ('让它慢些，黏土想留给另一个生产项目', 'y')]),
        ('学校已经能建，眼下也能扩图书馆。人手只够一边先用，你先开谁？', 'V71 TECH LIB',
         [('先办学校，想把居民的教育慢慢养起来', 'g'), ('先扩馆，想把眼前已经等着的技术开出来', 'q')]),
    ]),
    ('地方够不够住和照料', '从房型、室内空间和 V71 托儿所做取舍。', [
        ('街区快住满了，科技已允许加二层。你先给旧房扩容，还是在城边再起几户？', 'HOME START TECH',
         [('加二层，想把同一段街继续住下去', 'y'), ('外面再建，想让街区往没做过的方向长', 'w')]),
        ('V71 有托儿所，新社区也还缺住处。预算只够先建一项，你先办哪边？', 'V71 DAY HOME',
         [('办托儿所，想先给已有孩子的家庭用上', 'o'), ('先建住处，想让新到的人有地方住', 'g')]),
        ('寒城又添了一段住宅。你先加附近的取暖点，还是先打理几间屋的隔热设施？', 'CLIMATE HOME START',
         [('先做取暖点，想给整条街的人共用', 'o'), ('先修几间屋，想把住处一户户补好', 'g')]),
    ]),
    ('进口出口先拨哪边的钱', '借游戏交易协议、仓储占用和不同补货方式读偏好。', [
        ('贸易协议有了。一边缺家具，另一边水果堆得满。你先设进口家具，还是从出口多的水果做起？', 'TRADE STORE',
         [('先补家具，想把被卡住的建设接上', 'q'), ('先出水果，我想让库里多出来的东西开始流转', 'y')]),
        ('材料只缺一小批。你在外交页直接换，还是准备进口站，之后再按同一方式补？', 'TRADE STORE',
         [('直接换，这趟只想把眼前的缺口补上', 'q'), ('用进口站，之后长期还会需要这种货', 'y')]),
        ('出口商品报价变了。你先去看还有多少货能放，还是先看价格对利润的影响？', 'TRADE LOG STORE',
         [('先看库存，眼下我更关心仓里腾不腾得出', 'y'), ('先看价格，想知道上次估的有没有变', 'f')]),
    ]),
    ('居民页和地图哪边先看', '用真实居民树、工作反馈和土壤叠图比较观察习惯。', [
        ('居民页能点开家庭树。你继续看一个居民的同胞和亲属，还是先回到他现在的日常面板？', 'V71 DAY',
         [('看家庭树，想知道这几家人怎么连在一起', 's'), ('看日常，想确认他现在是什么状态', 'f')]),
        ('新城最大的仓总感觉不够用。你先翻设施维护，还是查它的工作人员是不是分去别处了？', 'LOG STORE',
         [('看维护，想弄清库房本身哪里出了问题', 'p'), ('看人手，想确认全城的岗位有没有挤在一起', 'y')]),
        ('农田扩到河边前，土壤与水分都能覆盖显示。你先只看哪块最肥，还是把湿度一起对照？', 'START FARM',
         [('先看肥地，我想找块合适的地先试种', 'i'), ('一起对照，想把这片田的条件看清', 'p')]),
    ]),
    ('第一次落城留下什么', '回看城名旗帜、地图和开局种群的投入。', [
        ('回想第一座 Cretonian 城，你更记得自己给它取的名字和旗子，还是第一片农田在哪儿？', 'START SPECIES FARM',
         [('记得名字和旗子，一眼就知道是自己开的城', 'r'), ('记得农田，后来城市一直围着那一片长', 'h')]),
        ('玩过寒地和温带后，你更喜欢同一类房子在不同气候下的样子，还是看它们后来能养多少人口？', 'CLIMATE HOME START',
         [('先想到房子的样子，换个环境就有新感觉', 'a'), ('先想到人口，我喜欢看城市一层层变大', 'g')]),
        ('换过开局族群后，你最记得居民的生活偏好变了，还是新开的城市从地图上看不一样了？', 'SPECIES FOOD STEAM',
         [('记得偏好，换了一批人就要多留意几件事', 'o'), ('记得地图，换个开头想试新的布局', 'w')]),
    ]),
    ('仓库和食物跑顺的一刻', '回顾真实资源周转、库存拣选和渔场变化。', [
        ('第一次在仓库把食物箱分清，你更记得规整的货位，还是收成运进来时数字突然上升？', 'STORE FARM START',
         [('记得规整，把东西放对地方最让我舒服', 'y'), ('记得入库那下，等了一季终于看到结果', 'f')]),
        ('从第一座渔场到有固定鱼仓，你最记得在岸边圈范围，还是后来鱼真的能一直供到摊上？', 'FISH STORE FOOD',
         [('记得圈范围，水面上做出的样子很有意思', 'a'), ('记得摊上不断货，好几个环节终于连起来', 'y')]),
        ('秋收和自动补人的仓库一起跑起来后，你更记得第一批大收成，还是终于不用逐座点人？', 'LOG STORE FARM',
         [('记得收成，等过很久才看到那么多', 'g'), ('记得不用逐座点，整个城总算能分好活', 'y')]),
    ]),
    ('哪一页翻回去最有印象', '回顾可维护的科技和家庭树的长线记录。', [
        ('图书馆后来用过皮革。你更记得知识一下增长，还是记得那几个最早一直在馆里做事的人？', 'LIB TECH V71',
         [('记得知识涨了，很快能看出新材料的作用', 'f'), ('记得做事的人，感觉这地方一直有人照顾', 'o')]),
        ('第一次把家族树翻到祖辈，你更记得一个之前见过的姓，还是看清两位居民原来有亲缘？', 'V71 DAY',
         [('记得那个姓，路过时就会想起另一代', 's'), ('记得两人的联系，弄懂以后回头还能对上', 'p')]),
        ('点开过几项技术之后，你更想回看先开了哪一项，还是研究停下来后一项项补好的过程？', 'TECH LAB LIB',
         [('回看最早那项，想起自己当时在等什么', 'q'), ('看后来补好，弄顺之后总想核对一遍', 'f')]),
    ]),
    ('老城愿意回去哪一角', '用过的住房、进口或教育界面各有明确回顾。', [
        ('城里添过托儿所后，你先想起孩子能在那里待着，还是旧街区慢慢又多了那些家庭？', 'V71 DAY HOME',
         [('想到托儿所，那里后来总有人进出', 'h'), ('想到住下来的几家人，感觉街区有了变化', 'o')]),
        ('一条贸易路线连续换过几种货。回头你想看哪种东西最值，还是重看看最早的那座进货站？', 'TRADE STORE',
         [('看价表，想知道早期估计对了多少', 'f'), ('回到进货站，我还记得最早是哪边开始变忙', 'h')]),
        ('城变大以后，最想回到的是第一次把果园做起来的时候，还是开出一座学校后慢慢看到人长大？', 'FARM TECH V71',
         [('想回果园，一片地慢慢有收成最好记', 'g'), ('想回学校，几代居民走过那里挺有意思', 's')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《希克斯之歌》正式 V71 单人城市经营作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.songs-of-syx', '希克斯之歌', ['steam-1162750'],
    'Steam Windows 正式抢先体验 V71（public 23998889）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 1162750，官方中文《希克斯之歌》，Windows public 23998889。',
           '限定本体 V71 的虚构城市、族群、职位、仓储、贸易、教育和选址；较少见的族群保留英文识别名。',
           '不采用旧免费体验版、开发分支、未来 1.0 功能或现实治理建议。'),
)]
