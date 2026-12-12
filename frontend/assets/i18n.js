// The columns are Kazakh, Russian, and English. Record data and API enum values
// stay independent of the display language.
const languages = ["kk", "ru", "en"];
const copy = {
  skip: ["Хабарландыруларға өту", "К объявлениям", "Skip to listings"],
  home: ["Campus Lost & Found басты беті", "Главная Campus Lost & Found", "Campus Lost & Found home"],
  homeNav: ["Басты бет", "Главная", "Home"],
  nav: ["Негізгі мәзір", "Основное меню", "Main navigation"],
  language: ["Сайт тілі", "Язык сайта", "Site language"],
  theme: ["Қараңғы режим", "Тёмная тема", "Dark mode"],
  catalog: ["Хабарландырулар", "Объявления", "Listings"],
  allListings: ["Барлық хабарландырулар", "Все объявления", "All listings"],
  recentListings: ["Соңғы ашық хабарландырулар", "Последние открытые объявления", "Recent open listings"],
  noRecentListings: ["Әзірге ашық хабарландыру жоқ.", "Пока нет открытых объявлений.", "There are no open listings yet."],
  account: ["Жеке кабинет", "Личный кабинет", "My account"],
  accountNav: ["Жеке кабинет бөлімдері", "Разделы личного кабинета", "Account navigation"],
  accountGuest: [
    "Өз хабарландыруларыңыз бен өтініштеріңізді көру үшін жүйеге кіріңіз.",
    "Войдите, чтобы просматривать свои объявления и заявки.",
    "Sign in to view your listings and claims.",
  ],
  noMyListings: ["Әзірге хабарландыру жарияламадыңыз.", "Вы пока не публиковали объявления.", "You haven’t posted any listings yet."],
  mine: ["Менің жазбаларым", "Мои объявления", "My listings"],
  claims: ["Өтініштерім", "Мои заявки", "My claims"],
  faq: ["Жиі қойылатын сұрақтар", "Частые вопросы", "Frequently asked questions"],
  faqNav: ["Сұрақтар", "Вопросы", "FAQ"],
  moderation: ["Модерация", "Модерация", "Moderation"],
  moderationActivity: ["Сайт белсенділігі", "Активность сайта", "Platform activity"],
  moderationQueue: ["Шағымдар", "Жалобы", "Reports"],
  moderationUsers: ["Пайдаланушылар", "Пользователи", "Users"],
  moderationRecent: ["Соңғы 7 күндегі жазбалар", "Объявления за 7 дней", "Listings in the last 7 days"],
  moderationPending: ["Қаралудағы шағымдар", "Жалобы на рассмотрении", "Pending reports"],
  moderationHidden: ["Жасырылған жазбалар", "Скрытые объявления", "Hidden listings"],
  moderationSignIn: ["Әкімші аккаунтымен кіріңіз.", "Войдите как администратор.", "Sign in with an administrator account."],
  reportState: ["Шағым күйі", "Статус жалобы", "Report status"],
  reportListing: ["Хабарландыруға шағымдану", "Пожаловаться на объявление", "Report a listing"],
  reportReason: ["Шағым себебі", "Причина жалобы", "Report reason"],
  chooseReportReason: ["Себебін таңдаңыз", "Выберите причину", "Choose a reason"],
  reportDetails: ["Түсініктеме (міндетті емес)", "Комментарий (необязательно)", "Details (optional)"],
  sendReport: ["Шағым жіберу", "Отправить жалобу", "Send report"],
  reportSent: ["Шағым әкімшіге жіберілді.", "Жалоба отправлена модератору.", "Report sent to moderation."],
  reportDismiss: ["Шағымды жабу", "Закрыть жалобу", "Dismiss report"],
  reportDismissed: ["Жабылды", "Закрыта", "Dismissed"],
  reportHide: ["Жазбаны жасыру", "Скрыть объявление", "Hide listing"],
  reportHidden: ["Жасырылды", "Объявление скрыто", "Listing hidden"],
  confirmReportHide: ["Бұл хабарландыруды жасырасыз ба?", "Скрыть это объявление?", "Hide this listing?"],
  reportedListingRemoved: ["Өшірілген хабарландыру", "Объявление удалено", "Deleted listing"],
  noReports: ["Бұл күйде шағым жоқ.", "Жалоб с таким статусом нет.", "No reports match this status."],
  reviewedAt: ["Қаралды", "Рассмотрено", "Reviewed"],
  "reportReason.spam": ["Спам", "Спам", "Spam"],
  "reportReason.inappropriate": ["Орынсыз мазмұн", "Неподходящее содержание", "Inappropriate content"],
  "reportReason.personal_data": ["Жеке дерек жарияланған", "Опубликованы личные данные", "Personal information"],
  "reportReason.other": ["Басқа себеп", "Другая причина", "Other"],
  signIn: ["Кіру", "Войти", "Sign in"],
  signOut: ["Шығу", "Выйти", "Sign out"],
  publish: ["Жариялау", "Опубликовать", "Post a listing"],
  campusBoard: ["Кампус ішіндегі іздеу тақтасы", "Бюро находок кампуса", "Campus lost and found"],
  heroLead: ["Жоғалған заттар", "Потеряли вещь?", "Lost something?"],
  heroAccent: ["иесін тапсын.", "Найдите её здесь.", "Find it here."],
  heroDescription: [
    "Кампуста зат жоғалттыңыз ба немесе тауып алдыңыз ба? Іздеңіз, хабарландыру қалдырыңыз, затты иесіне қайтарыңыз.",
    "Потеряли или нашли вещь в кампусе? Просмотрите объявления или опубликуйте своё, чтобы вещь вернулась к владельцу.",
    "Lost or found something on campus? Browse the listings or post one to help get it back to its owner.",
  ],
  searchItems: ["Зат іздеу", "Найти вещь", "Find an item"],
  addListing: ["Хабарландыру қосу", "Подать объявление", "Post a listing"],
  catalogHint: ["Кампуста жоғалған және табылған заттар.", "Потерянные и найденные вещи в кампусе.", "Lost and found items on campus."],
  mineHint: ["Өз хабарландыруларыңызды және келген өтініштерді басқарыңыз.", "Управляйте объявлениями и входящими заявками.", "Manage your listings and incoming claims."],
  claimsHint: ["Жіберген өтініштеріңіздің күйін тексеріңіз.", "Проверяйте статус отправленных заявок.", "Check the status of the claims you’ve sent."],
  type: ["Хабарландыру түрі", "Тип объявления", "Listing type"],
  all: ["Барлығы", "Все", "All"],
  found: ["Табылған", "Найдено", "Found"],
  lost: ["Жоғалған", "Потеряно", "Lost"],
  returned: ["Қайтарылды", "Возвращено", "Returned"],
  pending: ["Қаралуда", "На рассмотрении", "Pending"],
  accepted: ["Қабылданды", "Принята", "Accepted"],
  rejected: ["Қабылданбады", "Отклонена", "Rejected"],
  filterSearch: ["Хабарландыру іздеу", "Поиск объявлений", "Search listings"],
  searchLabel: ["Затты іздеу", "Поиск вещи", "Search for an item"],
  searchPlaceholder: ["Затты іздеу…", "Поиск вещи…", "Search for an item…"],
  category: ["Санат", "Категория", "Category"],
  location: ["Орын", "Место", "Location"],
  allCategories: ["Барлық санат", "Все категории", "All categories"],
  allLocations: ["Барлық орын", "Все места", "All locations"],
  previous: ["Алдыңғы", "Назад", "Previous"],
  next: ["Келесі", "Далее", "Next"],
  faqHint: ["Зат іздеу, хабарландыру жариялау және өтініштерді басқару туралы.", "О поиске вещей, публикации объявлений и обработке заявок.", "Find out how to search, post a listing, and manage claims."],
  signInTitle: ["Жүйеге кіру", "Вход в аккаунт", "Sign in"],
  signInHint: ["Хабарландыру жариялау және өтініш жіберу үшін кіріңіз.", "Войдите, чтобы публиковать объявления и отправлять заявки.", "Sign in to post listings and send claims."],
  signUpTitle: ["Аккаунт ашу", "Создание аккаунта", "Create an account"],
  signUp: ["Тіркелу", "Зарегистрироваться", "Sign up"],
  accountExists: ["Аккаунтыңыз бар ма?", "Уже есть аккаунт?", "Already have an account?"],
  accountMissing: ["Аккаунтыңыз жоқ па?", "Нет аккаунта?", "Don’t have an account?"],
  name: ["Аты-жөніңіз", "Имя и фамилия", "Full name"],
  email: ["Email", "Электронная почта", "Email"],
  password: ["Құпиясөз", "Пароль", "Password"],
  close: ["Жабу", "Закрыть", "Close"],
  newListing: ["Жаңа хабарландыру", "Новое объявление", "New listing"],
  editListing: ["Хабарландыруды өңдеу", "Редактировать объявление", "Edit listing"],
  save: ["Сақтау", "Сохранить", "Save"],
  foundItem: ["Зат таптым", "Я нашёл вещь", "I found an item"],
  lostItem: ["Зат жоғалттым", "Я потерял вещь", "I lost an item"],
  title: ["Заттың атауы", "Название вещи", "Item name"],
  titlePlaceholder: ["Мысалы, қара құлаққап", "Например, чёрные наушники", "For example, black headphones"],
  chooseCategory: ["Санат таңдаңыз", "Выберите категорию", "Choose a category"],
  chooseLocation: ["Орын таңдаңыз", "Выберите место", "Choose a location"],
  eventLocation: ["Оқиға орны", "Где это произошло", "Where it happened"],
  eventDate: ["Оқиға күні", "Дата", "Date it happened"],
  description: ["Сипаттамасы", "Описание", "Description"],
  descriptionPlaceholder: [
    "Заттың түсін, жағдайын немесе оны қай жерде көргеніңізді жазыңыз.",
    "Опишите цвет, состояние вещи или место, где её видели.",
    "Describe the item’s color, condition, or where you saw it.",
  ],
  cancel: ["Бас тарту", "Отмена", "Cancel"],
  itemDetails: ["Зат туралы", "О вещи", "Item details"],
  details: ["Толығырақ", "Подробнее", "View details"],
  deleteListing: ["Хабарландыруды өшіру", "Удалить объявление", "Delete listing"],
  deleteWarning: ["Осы хабарландыру мен оған келген өтініштер өшіріледі.", "Объявление и все заявки к нему будут удалены.", "This listing and all claims on it will be deleted."],
  delete: ["Өшіру", "Удалить", "Delete"],
  edit: ["Өңдеу", "Редактировать", "Edit"],
  retry: ["Қайта жүктеу", "Загрузить снова", "Reload"],
  loading: ["Жүктелуде…", "Загрузка…", "Loading…"],
  noClaims: ["Әзірге өтініш жіберген жоқсыз.", "Вы пока не отправляли заявки.", "You haven’t sent any claims yet."],
  noListings: ["Хабарландыру табылмады. Басқа сүзгіні қолданып көріңіз.", "Объявления не найдены. Попробуйте изменить фильтры.", "No listings found. Try changing your filters."],
  signedIn: ["Жүйеге кірдіңіз.", "Вы вошли в аккаунт.", "You’re signed in."],
  signedOut: ["Жүйеден шықтыңыз.", "Вы вышли из аккаунта.", "You’re signed out."],
  sessionExpired: ["Сессия аяқталды. Жүйеге қайта кіріңіз.", "Сеанс завершён. Войдите снова.", "Your session has ended. Please sign in again."],
  listingSaved: ["Өзгерістер сақталды.", "Изменения сохранены.", "Changes saved."],
  listingPosted: ["Хабарландыру жарияланды.", "Объявление опубликовано.", "Listing posted."],
  listingDeleted: ["Хабарландыру өшірілді.", "Объявление удалено.", "Listing deleted."],
  claimClosed: ["Зат қайтарылды. Өтініштер жабық.", "Вещь возвращена. Приём заявок закрыт.", "The item was returned. Claims are closed."],
  claimPending: ["Өтінішіңіз қаралуда.", "Ваша заявка на рассмотрении.", "Your claim is pending."],
  signInToClaim: ["Кіру және өтініш жіберу", "Войти и отправить заявку", "Sign in to send a claim"],
  incomingClaims: ["Келген өтініштер", "Входящие заявки", "Incoming claims"],
  loadingClaims: ["Өтініштер жүктелуде…", "Загрузка заявок…", "Loading claims…"],
  noIncomingClaims: ["Әзірге өтініш түскен жоқ.", "Заявок пока нет.", "No claims yet."],
  describeItem: ["Затты сипаттаңыз", "Опишите вещь", "Describe the item"],
  message: ["Өтініш мәтіні", "Текст заявки", "Claim message"],
  claimPlaceholder: [
    "Заттың ерекше белгісі немесе оны қайдан тапқаныңыз…",
    "Отличительная особенность вещи или место, где вы её нашли…",
    "Describe a distinctive feature or where you found it…",
  ],
  sendClaim: ["Өтініш жіберу", "Отправить заявку", "Send claim"],
  claimSent: ["Өтініш жіберілді.", "Заявка отправлена.", "Claim sent."],
  claimAccepted: ["Өтініш қабылданды. Зат қайтарылды.", "Заявка принята. Вещь отмечена как возвращённая.", "Claim accepted. The item is marked as returned."],
  claimRejected: ["Өтініш қабылданбады.", "Заявка отклонена.", "Claim rejected."],
  accept: ["Қабылдау", "Принять", "Accept"],
  reject: ["Қабылдамау", "Отклонить", "Reject"],
  "category.electronics": ["Электроника", "Электроника", "Electronics"],
  "category.keys": ["Кілттер", "Ключи", "Keys"],
  "category.documents": ["Құжаттар", "Документы", "Documents"],
  "category.accessories": ["Сөмке және аксессуар", "Сумки и аксессуары", "Bags and accessories"],
  "category.clothing": ["Киім", "Одежда", "Clothing"],
  "category.other": ["Басқа", "Другое", "Other"],
  "location.library": ["Кітапхана", "Библиотека", "Library"],
  "location.main": ["Бас корпус", "Главный корпус", "Main building"],
  "location.cafeteria": ["Асхана", "Столовая", "Cafeteria"],
  "location.sports": ["Спорт кешені", "Спорткомплекс", "Sports center"],
  "location.dorm": ["Жатақхана", "Общежитие", "Residence hall"],
  "location.other": ["Басқа орын", "Другое место", "Other location"],
  "error.network": ["Серверге қосылу мүмкін болмады. Байланысты тексеріңіз.", "Не удалось подключиться к серверу. Проверьте соединение.", "Couldn’t connect to the server. Check your connection."],
  "error.generic": ["Сұрау орындалмады. Қайта көріңіз.", "Не удалось выполнить запрос. Попробуйте снова.", "The request failed. Please try again."],
  "error.field": ["Өріс", "Поле", "Field"],
  "error.required": ["Осы өрісті толтырыңыз.", "Заполните это поле.", "Fill in this field."],
  "error.email_format": ["Email мекенжайын тексеріңіз.", "Проверьте адрес электронной почты.", "Check the email address."],
  "error.short": ["Кемінде {limit} таңба енгізіңіз.", "Введите не менее {limit} симв.", "Enter at least {limit} characters."],
  "error.long": ["Ең көбі {limit} таңба енгізіңіз.", "Введите не более {limit} симв.", "Enter no more than {limit} characters."],
  "error.invalid_field": ["Мәнді тексеріңіз.", "Проверьте значение.", "Check the value."],
  "error.unauthorized": ["Жүйеге қайта кіріңіз.", "Войдите снова.", "Please sign in again."],
  "error.invalid_credentials": ["Email немесе құпиясөз қате.", "Неверная почта или пароль.", "The email or password is incorrect."],
  "error.email_registered": ["Бұл email бұрын тіркелген.", "Этот адрес уже зарегистрирован.", "This email is already registered."],
  "error.not_author": ["Бұл әрекет хабарландыру авторына ғана қолжетімді.", "Это действие доступно только автору объявления.", "Only the listing author can do this."],
  "error.item_missing": ["Хабарландыру табылмады.", "Объявление не найдено.", "Listing not found."],
  "error.claim_missing": ["Өтініш табылмады.", "Заявка не найдена.", "Claim not found."],
  "error.own_claim": ["Өз хабарландыруыңызға өтініш жібере алмайсыз.", "Нельзя отправить заявку на собственное объявление.", "You can’t claim your own listing."],
  "error.item_returned": ["Зат қайтарылды. Өтініштер жабық.", "Вещь возвращена. Приём заявок закрыт.", "The item was returned. Claims are closed."],
  "error.duplicate_claim": ["Осы затқа жіберілген өтінішіңіз әлі қаралуда.", "Ваша заявка на эту вещь ещё рассматривается.", "You already have a pending claim for this item."],
  "error.claim_decided": ["Өтінішке шешім бұрын қабылданған немесе зат қайтарылған.", "Решение уже принято или вещь возвращена.", "The claim was already decided or the item was returned."],
  "error.database_unavailable": ["Дерекқорға қосылу мүмкін болмады.", "Не удалось подключиться к базе данных.", "Couldn’t connect to the database."],
  "error.admin_required": ["Бұл бөлім әкімшіге ғана қолжетімді.", "Раздел доступен только администраторам.", "This page is only available to administrators."],
  "error.report_duplicate": ["Бұл хабарландыруға жіберген шағымыңыз әлі қаралуда.", "Ваша жалоба уже на рассмотрении.", "You already have a pending report for this listing."],
  "error.report_missing": ["Шағым табылмады.", "Жалоба не найдена.", "Report not found."],
  "error.report_reviewed": ["Бұл шағым қаралып қойған.", "Эта жалоба уже рассмотрена.", "This report has already been reviewed."],
  "error.report_item_removed": ["Хабарландыру өшірілген. Шағымды жабуға болады.", "Объявление удалено. Жалобу можно закрыть.", "The listing was deleted. You can dismiss the report."],
};

export const faqEntries = [
  [
    ["Зат жоғалтсам не істеймін?", "Что делать, если я потерял вещь?", "What should I do if I lost something?"],
    [
      "Алдымен «Табылған» хабарландыруларды қарап, орын мен санат бойынша іздеңіз. Затыңыз шықпаса, «Зат жоғалттым» түрін таңдап, хабарландыру жариялаңыз.",
      "Сначала откройте вкладку «Найдено» и отфильтруйте объявления по месту и категории. Если вещи нет, опубликуйте объявление с типом «Я потерял вещь».",
      "Start with the Found tab and filter by location and category. If your item isn’t listed, post a listing using “I lost an item.”",
    ],
  ],
  [
    ["Зат тауып алсам қалай жариялаймын?", "Как сообщить о найденной вещи?", "How do I report a found item?"],
    [
      "«Хабарландыру қосу» батырмасын басып, «Зат таптым» түрін таңдаңыз. Атауын, санатын, орнын, күнін және қысқа сипаттамасын енгізіңіз. Иесі растай алатын бір ерекше белгіні өзіңізге қалдырыңыз.",
      "Нажмите «Подать объявление» и выберите «Я нашёл вещь». Укажите название, категорию, место, дату и краткое описание. Оставьте одну особую примету, которую сможет назвать владелец.",
      "Choose “Post a listing,” then “I found an item.” Enter its name, category, location, date, and a short description. Keep one distinctive feature private so the owner can identify it.",
    ],
  ],
  [
    ["Іздеу мен сүзгілер қалай жұмыс істейді?", "Как работают поиск и фильтры?", "How do search and filters work?"],
    [
      "Іздеу заттың атауы мен сипаттамасын қарайды. Нәтижені тарылту үшін «Табылған» немесе «Жоғалған» түрін, санатын және орнын таңдаңыз.",
      "Поиск проверяет название и описание вещи. Чтобы сузить результаты, выберите вкладку «Найдено» или «Потеряно», категорию и место.",
      "Search checks listing titles and descriptions. Narrow the results with the Found or Lost tab and the category and location filters.",
    ],
  ],
  [
    ["Аккаунт қашан қажет?", "Когда нужен аккаунт?", "When do I need an account?"],
    [
      "Хабарландыруларды аккаунтсыз көре аласыз. Жариялау, өтініш жіберу және өз жазбаларыңызды басқару үшін электрондық пошта арқылы тіркеліп, жүйеге кіріңіз.",
      "Просматривать объявления можно без аккаунта. Зарегистрируйтесь по электронной почте и войдите, чтобы публиковать объявления, отправлять заявки и управлять своими записями.",
      "You can browse without an account. Sign up with an email address and sign in to post listings, send claims, or manage your own posts.",
    ],
  ],
  [
    ["Өтінішке не жазамын?", "Что написать в заявке?", "What should I put in a claim?"],
    [
      "Зат сіздікі болса, оның ерекше белгісін сипаттаңыз. Жоғалған затты тапсаңыз, оны қай жерден тапқаныңызды жазыңыз.",
      "Если вещь ваша, опишите её отличительную особенность. Если вы нашли потерянную вещь, укажите, где именно.",
      "If the item is yours, describe a distinctive feature. If you found someone’s lost item, say where you found it.",
    ],
  ],
  [
    ["Өтініш мәтінін кім көреді?", "Кто видит текст заявки?", "Who can see my claim?"],
    [
      "Мәтін өтініш жіберуші мен хабарландыру авторына көрінеді. Жария хабарландыруға құпиясөз, құжат нөмірі немесе телефон сияқты жеке деректерді жазбаңыз.",
      "Текст видят отправитель заявки и автор объявления. Не публикуйте в открытом объявлении пароли, номера документов или личные телефоны.",
      "The requester and the listing author can see the message. Keep passwords, ID numbers, and personal phone numbers out of public listings.",
    ],
  ],
  [
    ["Өтінішімнің күйін қайдан көремін?", "Где посмотреть статус заявки?", "Where can I check my claim status?"],
    [
      "Жүйеге кіріп, «Өтініштерім» бөлімін ашыңыз. Әр өтініштің күйі «Қаралуда», «Қабылданды» немесе «Қабылданбады» деп көрсетіледі.",
      "Войдите и откройте «Мои заявки». Рядом с каждой заявкой отображается статус «На рассмотрении», «Принята» или «Отклонена».",
      "Sign in and open My claims. Each claim shows whether it’s pending, accepted, or rejected.",
    ],
  ],
  [
    ["Өтінішті кім қабылдайды?", "Кто принимает заявку?", "Who can accept a claim?"],
    [
      "Өтінішті тек хабарландыру авторы қабылдайды. Бір өтініш қабылданғанда, зат «Қайтарылды» деп белгіленіп, қалған өтініштер жабылады.",
      "Решение принимает только автор объявления. Когда он принимает одну заявку, вещь отмечается как возвращённая, а остальные заявки закрываются.",
      "Only the listing author can accept a claim. When one is accepted, the item is marked as returned and the other claims are closed.",
    ],
  ],
  [
    ["Өз хабарландыруымды қалай өңдеймін немесе өшіремін?", "Как изменить или удалить своё объявление?", "How do I edit or delete my listing?"],
    [
      "«Менің жазбаларым» бөлімінен хабарландыруды ашып, «Өңдеу» немесе «Өшіру» батырмасын басыңыз. Хабарландыру өшірілсе, оған келген өтініштер де өшіріледі.",
      "Откройте объявление в разделе «Мои объявления» и нажмите «Редактировать» или «Удалить». Вместе с объявлением удаляются и его заявки.",
      "Open the listing in My listings and choose Edit or Delete. Deleting a listing also deletes its claims.",
    ],
  ],
  [
    ["Затты қашан «Қайтарылды» деп белгілеймін?", "Когда отмечать вещь как возвращённую?", "When should I mark an item as returned?"],
    [
      "Заттың иесін анықтап, затты қайтарған соң тиісті өтінішті қабылдаңыз. Қабылдау әрекеті заттың күйін бірден өзгертеді.",
      "Убедитесь, что вещь передана владельцу, затем примите нужную заявку. Статус вещи изменится сразу после принятия.",
      "Once you’ve confirmed the owner and handed back the item, accept the appropriate claim. Accepting it changes the listing status immediately.",
    ],
  ],
];

const countForms = {
  listings: [
    {other: "{count} хабарландыру"},
    {one: "{count} объявление", few: "{count} объявления", many: "{count} объявлений", other: "{count} объявления"},
    {one: "{count} listing", other: "{count} listings"},
  ],
  claims: [
    {other: "{count} өтініш"},
    {one: "{count} заявка", few: "{count} заявки", many: "{count} заявок", other: "{count} заявки"},
    {one: "{count} claim", other: "{count} claims"},
  ],
};

export function readPreference(key) {
  try { return localStorage.getItem("campus." + key); } catch { return null; }
}

export function savePreference(key, value) {
  try { localStorage.setItem("campus." + key, value); } catch { /* Preferences still apply to the current page. */ }
}

export let language = "kk";
let languageIndex = 0;

export function setLanguage(value) {
  languageIndex = languages.includes(value) ? languages.indexOf(value) : 0;
  language = languages[languageIndex];
  document.documentElement.lang = language;
}

export function t(key, values = {}) {
  const label = Object.hasOwn(copy, key) ? copy[key][languageIndex] : "";
  return label.replace(/\{(\w+)\}/g, (_, name) => values[name] ?? "");
}

export function localized(entry) {
  return entry[languageIndex];
}

export function countLabel(type, count) {
  const forms = countForms[type][languageIndex];
  const plural = new Intl.PluralRules(language).select(count);
  return (forms[plural] ?? forms.other).replace("{count}", new Intl.NumberFormat(language).format(count));
}

export function translatePage() {
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    element.textContent = t(element.dataset.i18n);
  });
  document.querySelectorAll("[data-i18n-aria]").forEach((element) => {
    element.setAttribute("aria-label", t(element.dataset.i18nAria));
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
    element.placeholder = t(element.dataset.i18nPlaceholder);
  });
  document.querySelectorAll("[data-i18n-content]").forEach((element) => {
    element.content = t(element.dataset.i18nContent);
  });
}
