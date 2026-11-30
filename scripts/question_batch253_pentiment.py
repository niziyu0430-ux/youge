"""Pentiment, Steam PC base story in Tassing and Kiersau Abbey."""
from question_authoring import pack, question, source


CORE = 'PENT253_CORE'
MECH = 'PENT253_MECHANICS'
CASES = 'PENT253_CASES'
MURAL = 'PENT253_MURAL'
FEAST = 'PENT253_FEAST'
ART = 'PENT253_ART'
SOURCES = [
    source(CORE, '黑曜石：Pentiment 官方网站', 'https://pentiment.obsidian.net/',
           'developer_product_and_accessibility', '工作地点、塔辛与凯尔苏修道院|可选学术与生活背景、对话影响代际剧情|易读字体与字幕设置'),
    source(MECH, 'Christopher Williams 的一手游玩手册：时段、背景、对话',
           'https://gamefaqs.gamespot.com/pc/370633-pentiment/faqs/82597',
           'firsthand_gameplay_documentation', '共进午饭和晚饭推进时段|游学、生活、学位和第二幕旅行背景|人物记住作答并影响说服|第三幕壁画|原版多周目',
           '内容是作者实玩记录，通用叙事和交互与 PC 官方资料交叉；不引用主机按键、奖杯条件或最优路线。'),
    source(CASES, 'Steam 玩家实玩记录：男爵与奥托的调查',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=2895289003',
           'firsthand_pc_playthrough', '第一幕：勒基、奥蒂利亚、费伦茨和玛蒂尔达线索|第二幕：马丁、账目、酒馆等不同调查线|每日时限和分开走的路线'),
    source(MURAL, '一手 PC 实玩：壁画选择与结尾',
           'https://www.pcinvasion.com/PENTIMENT-FINAL-MURAL-ENDINGS-GUIDE/',
           'firsthand_pc_playthrough', '早期壁画可画旧信仰、罗马或移居|部分选项取决于此前调查|教堂、旧遗迹和镇民记忆在第三幕交汇'),
    source(FEAST, '一手实玩：第三幕两段剧情',
           'https://www.trueachievements.com/game/Pentiment/walkthrough/10',
           'firsthand_gameplay_documentation', '最后一部分壁画、节庆饼干拼摆与演讲|印刷坊的父女情节',
           '只取 PC 也具有的剧情和机制，不采用主机操作按键或固定成就数量。'),
    source(ART, 'Noclip 实地访谈：黑曜石团队谈 Pentiment',
           'https://www.youtube.com/watch?v=ffIdgOBYwbc', 'developer_interview',
           '叙事反应与操作段 45:17|字体段 59:38|书页边饰段 1:05:46|最终幕 1:09:45'),
]
for record in SOURCES:
    record['checked_at'] = '2026-12-01'


def slot(number, scene, purpose, first, second, third):
    first_text, first_labels, first_signals, first_source = first
    second_text, second_labels, second_signals, second_source = second
    third_text, third_labels, third_signals, third_source = third
    alt = (second_text, second_labels, second_signals)
    row = question(number, scene, first_text, first_labels, first_signals, purpose, first_source, alt)
    row['variants'][1]['source_ids'] = second_source.split()
    third_row = question(number, scene, third_text, third_labels, third_signals, purpose, third_source, alt)
    third_variant = third_row['variants'][0]
    third_variant.update(key='ALT2', scene=scene + '的第三个场景')
    row['variants'].append(third_variant)
    return row


QUESTIONS = [
    slot(1, '安德烈亚斯以前是怎样的人', '从已验证的背景菜单区分扮演偏好与想打开的对话。',
        ('刚到塔辛，东家问安德烈亚斯以前在哪儿游学。你想给他哪段过去？',
         '选意大利，让他谈起那边的城市和画|选低地地区，看看会多出哪些谈话|选巴塞尔，试这个地方的经历会在哪里派上用场', 'role_player w try_action_variant', CORE+' '+MECH),
        ('安德烈亚斯的生活背景马上定下来了。你会选哪种？',
         '工匠。我想看一个一门心思画画的人|书虫。我想跟着他读到更多书|商人。我想看他怎么算账、谈生意', 'role_player collector management_status_review', CORE+' '+MECH),
        ('路上男爵问你在大学念什么。你给安德烈亚斯选哪个学位？',
         '神学，想听他怎么谈修道院的规矩|帝国法，想在有争执时从法律问起|医学，想看医学生会怎么观察和提问', 'story_keeper puzzle_breaker scene_inspection', CORE+' '+MECH)),
    slot(2, '只吃得上一家的饭', '把进餐放回游戏时间限制，区分查事和了解镇民。',
        ('塔辛午饭时间到了。地图上有两处能去吃饭，这一顿只能去一家。你挑谁？',
         '去刚接上线索的那家，看看饭桌上说不说这件事|去还没一起吃过饭的那家，认识一下他们', 'p w', MECH),
        ('修道院里没问完的事还记着。晚饭时地图上既有你熟悉的家，也有另一户。你先坐哪桌？',
         '回跟安德烈亚斯熟的人家，把上次的谈话听完|去另一桌，听听这个家对修道院怎么看', 'story_keeper w', MECH+' '+CORE),
        ('饭桌上话题转到塔辛的旧事。眼前既能追问，也能让对方把现在的近况说完。你偏哪种？',
         '问清旧事是谁提起的，拿它和前面听过的比|顺着对方说的近况聊，听听这个家现在怎么样', 'p story_keeper', MECH+' '+ART)),
    slot(3, '第一幕的调查先跟哪条', '用有限时段衡量线索和人物，不要求选出定论。',
        ('男爵出事后，勒基和奥蒂利亚各有一条线。只剩一段调查时间。先去哪边？',
         '跟石匠勒基那条，看他和男爵怎样结怨|去找奥蒂利亚，听她讲自己和修道院的旧事', 'puzzle_process_recording story_keeper', CASES+' '+MECH),
        ('第一幕还剩一个可推进的时段。费伦茨的神秘活动和玛蒂尔达的旧事都能继续查。你追哪条？',
         '追费伦茨的资料，把奇怪的记号和文字对一对|去找玛蒂尔达的证人，先弄清他们经历过什么', 'p story_keeper', CASES+' '+MECH),
        ('离见执事官只剩一段时间。你手上的某条线差个证人，另有一条还没碰。你去哪？',
         '把眼前那条查完，知道陈述能说到哪|换一条没碰过的线，看看还能发现什么', 'stated_objective_progress w', CASES+' '+MECH)),
    slot(4, '角色会记住哪些话', '观察保持角色说法、收集新细节与顾及关系。',
        ('谈话里亮起了安德烈亚斯的背景选项。也可以就按平常的口气回。你这次怎么答？',
         '用背景选项，让这个安德烈亚斯说自己会说的话|走普通选项，留心对方有没有继续说下去', 'role_player scene_inspection', CORE+' '+MECH),
        ('说服界面弹出，几句旧话都记在里面。过了这次对话，你打算留心什么？',
         '记下是哪次谈话影响了说服，留待下周目试|接着聊，先看看对方现在愿意说到哪', 'puzzle_process_recording story_keeper', MECH+' '+ART),
        ('一句不好接的话之后，选项下出现了思考气泡。你先做什么？',
         '点开气泡，让安德烈亚斯听一听良心怎么说|直接选我觉得这个角色这时会说的话', 'scene_inspection role_player', MECH+' '+ART)),
    slot(5, '见执事官时先说什么', '衡量叙事、可核对线索与承担选择，不把答案当是非评判。',
        ('见执事官前，你同时有一件物证和一段听来的旧事可以提。你先讲哪一个？',
         '先说我亲眼核对过的东西|先讲这个人和男爵的那段关系', 'p story_keeper', CASES+' '+MECH),
        ('执事官要你说调查结果。你查完一条线，但另一条只知道开头。你更愿意怎么选？',
         '按有依据的那条线陈述，接受后果|把已知和猜测分开，尽量只讲我确实见过的事', 'accept_story_outcome puzzle_process_recording', CASES+' '+MECH),
        ('第一幕里，你注意到一段对话留了后手，调查却一直没走那边。现在快过这一幕了。你怎么办？',
         '先跟当前路线到结尾，下周目再走别的|挑现在还来得及问的那个人，把疑点问出来', 'accept_story_outcome seek_other_route', CASES+' '+MECH)),
    slot(6, '七年后回来先看谁', '复访塔辛时，区分想看人的变化和推进眼前调查。',
        ('第二幕回塔辛，又看到了以前熟悉的人。离下一顿饭还有时间。先去哪里？',
         '先找老相识，看看这几年各家过得怎样|先去翻地图，看看有哪个地方我没来过', 'story_keeper w', CORE+' '+MECH),
        ('奥托案之后，眼前能查修道院账目，也有马丁回乡那条线。先走哪边？',
         '看账目，先弄清两笔数字为什么对不上|找马丁或认得他的人，听听他回来后像不像从前', 'p story_keeper', CASES+' '+MECH),
        ('第二幕问安德烈亚斯离开塔辛后去过哪儿。你选哪段经历？',
         '选法国，让他说说沿途见到的人和城|选波兰，看看陌生语言背景会带来什么对话|选英格兰，就按我给他设想的路线走', 'story_keeper w role_player', MECH+' '+CORE)),
    slot(7, '第三幕往哪儿找壁画素材', '区分访谈、探访现场和先决定画什么。',
        ('玛格达莱娜接下市政厅的壁画。要弄清塔辛以前是什么样，她先找哪一种材料？',
         '找镇上的老人，听他们记得的旧故事|去看旧遗迹，找那些在镇上还能看见的痕迹', 'story_keeper scene_inspection', MURAL+' '+ART),
        ('要画塔辛早期的历史。几种草案都已出现。你更愿意留下哪一段？',
         '画罗马遗迹和后来的移居者|画更早的旧信仰，让它留在镇的历史里', 'scene_inspection story_keeper', MURAL),
        ('她在找塔辛的基督教历史。教堂里的画能看，修道院也还有可问的人。先去哪？',
         '去教堂，从墙上留下的画找来历|先找修道院的人，听听那里的版本', 'scene_inspection story_keeper', MURAL+' '+ART)),
    slot(8, '停下来做一件镇上的小事', '看非主线乐趣来自手上操作、留意生活还是了解人。',
        ('节庆前要从一块面团上切出饼干。你手里还有几种模具。想先怎么摆？',
         '先搭配几种不一样的形状|先找边角能塞下的模具，看看能不能多切几块', 'style_director p', FEAST),
        ('玛格达莱娜要为壁画讲几句。你想让她先说什么？',
         '先讲塔辛的过去，比我们原来知道的更厚|先说这是她和镇里人一起留下的一段记忆', 'story_keeper role_player', FEAST+' '+ART),
        ('走过塔辛，附近有可以摸的小动物，也有还没聊过的镇民。你想先停在哪？',
         '停下来摸摸动物，再走下一站|先找那个还没说过话的人，听一听他在忙什么', 'cozy_resident w', MECH+' '+CORE)),
    slot(9, '塔辛哪次回来最有印象', '回顾人物、地点和旧选择的后续。',
        ('回想相隔多年再次走过塔辛。你最先注意到的是哪一类变化？',
         '旧日孩子长大后过上了什么日子|镇上的路和房舍成什么样了|我原来做过的选择，后来谁还记得', 'story_keeper scene_inspection accept_story_outcome', CORE+' '+MECH+' '+ART),
        ('再想起第一幕画书的那段日子。你最愿意回去看到谁或什么？',
         '修士皮耶罗在抄经室和安德烈亚斯说话|手抄本的图和边上的小装饰', 'story_keeper style_director', CORE+' '+MECH+' '+ART),
        ('回想玛格达莱娜和父亲在印刷坊里谈壁画。你最想再看哪一层？',
         '父女意见有出入时各自在意什么|几段历史最后怎样被她画到同一面墙上', 'story_keeper style_director', MURAL+' '+FEAST)),
    slot(10, '想怎么读这页', '回忆由字体、画面和档案带来的不同阅读方式。',
        ('有人说话时字形换了一种。你发现自己特别留意哪件事？',
         '这个人换到什么语气或身份才这样写|这页字和旁边画面摆在一起好不好看', 'story_keeper style_director', CORE+' '+ART),
        ('修道院那段字读起来有些费劲。游戏里有易读字体。你当时更想怎么读？',
         '换易读字体，把接下来的对话读顺|保留原来的样子，慢些读，看看字形和人物的关系', 'environment_setting_options_review style_director', CORE+' '+ART),
        ('回想画满边饰的手抄本页面。你停下来更多是做什么？',
         '放慢看看角落里画了谁和什么|往下读，想知道这个故事和塔辛往事怎么接', 'scene_inspection story_keeper', CORE+' '+ART)),
    slot(11, '哪一段愿意再调查', '区分补足见闻、换视角和追问故事后果。',
        ('回想玛蒂尔达那条线。要是再给你一个调查时段，你更愿意补什么？',
         '多听一位当时就在修道院的人怎么说|回头对一对哪条线索和哪段话连得上', 'story_keeper p', CASES+' '+MECH),
        ('再开第二幕，想起马丁回乡那件事。你更想试着查什么？',
         '换一位认识他的人问，从另一边听|把前后说法放在一起，弄清对不上的是哪句', 'seek_other_route p', CASES),
        ('第三幕走过旧教堂和留下的画。你最想再问谁？',
         '去听一个住了很久的镇民记得什么|回去问修道院的人当年怎么讲这段历史', 'w story_keeper', MURAL+' '+ART)),
    slot(12, '下一周目想改哪一笔', '用真实的不同开局、壁画分支或时间取舍回顾再玩动机。',
        ('如果下次从第一幕重开，你会先改什么？',
         '把安德烈亚斯换成另一种学术背景，听新对话|维持原背景，把原来漏掉的一餐和一条线补上', 'role_player seek_other_route', CORE+' '+MECH+' '+CASES),
        ('如果第三幕再做一次壁画，你想从哪里改起？',
         '让早期那一块换个题材，看看整幅图怎样变|选同一段历史，但多去听几个人，再决定画成什么', 'style_director story_keeper', MURAL+' '+ART),
        ('你还记得那次把一个下午用在同一条线，后来没空去别处。下一周目会怎么留这段时间？',
         '更早安排这条线，给当天留出余地|干脆把这个下午给上次错过的那个人', 'quest_progress_review seek_other_route', MECH+' '+CASES)),
]

PACKS = [pack('pentiment253', 'Pentiment', ['steam-1205520'],
              'PC 本体三幕剧情', QUESTIONS,
              ['沿用 Steam 简中商店的塔辛、凯尔苏修道院，核对背景、餐叙、调查时段和壁画的原版规则。',
               '对话与结局问题依据玩家已经见到的可选项，三组可替换情境尽量跨章节。'])]
