# CyberDOJO - Complete Project Documentation

## 📋 Project Overview

**CyberDOJO** is a **gamified educational platform** designed for children aged 6-12 to learn how to identify and resist digital threats in a safe, interactive environment. The platform combines education, gamification, and modern web technologies to create an engaging learning experience about cybersecurity concepts.

**Mission**: Teach children to recognize and resist social engineering attacks (phishing, grooming, identity theft, etc.) through interactive scenarios, quizzes, and mini-games.

**Target Audience**: Children 6-12 years old, parents, educators.

**Key Features**:
- Social Engineering Simulation (main interactive experience)
- Educational Quiz System (RF-03)
- Onboarding Risk Assessment
- Virtual Pets system
- Progression & Economy (points, levels, achievements)
- Mini-games (swipe, memory, quiz-based)

---

## 🏗️ 1. General System Architecture

### 1.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER (Web Browser)                           │
│                                                                 │
│  ┌─────────────────────┐                                       │
│  │   Vue 3 SPA         │                                       │
│  │   (Vite build)      │   HTTPS                             │
│  │   cyber-dojo-flame.vercel.app│                        │
│  └─────────────────────┘                                       │
│               │                                                   │
│               │ REST API (JWT)                                  │
│               │                                                   │
│  ┌─────────────────────┐                       ┌───────────────┐│
│  │   Railway (Django)  │───REST/JSON────▶│ OpenRouter/LLM││
│  │   cyberkids/        │           │  (Vercel)     ││
│  │   backend API       │           └───────────────┘│
│  │   .up.railway.app  │                       ┌───────────────┐│
│  └─────────────────────┘                       │ PostgreSQL    ││
│                                                 │ (Railway)     ││
│  ┌─────────────────────┐                       └───────────────┘│
│  │   Cloudinary CDN    │                                  │
│  │   (avatars, pets)   │                                  │
│  └─────────────────────┘                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 Component Isolation

| Layer | Technology | Isolation Method |
|---|---|---|
| **Frontend** | Vue 3 + TypeScript + Vite | CSP headers, sandbox iframes for LLM chat |
| **Backend** | Django 4 + DRF | JWT authentication, CORS origins, CSRF validation |
| **Data** | PostgreSQL | Row-level permissions, ForeignKey constraints |
| **Media** | Cloudinary | CDN offload, signed URLs, access controls |
| **LLM** | OpenRouter Aggregated | Timeout (10-15s), content filtering, pattern detection |
| **Execution** | External Sandbox | User code runs in isolated container (coding dojo pattern) |

### 1.3 Data Flow Diagram

```mermaid
flowchart TD
    subgraph Frontend [Vue 3 Frontend]
        A[User Interface] -->|HTTPS| B[API Calls]
        B -->|JWT Token| C[Authentication]
        C -->|Session Data| D[Game State]
    end
    
    subgraph Backend [Django REST Framework]
        D -->|POST JSON| E[Views/Endpoints]
        E -->|Validate| F[Models]
        F -->|Save| G[PostgreSQL]
        F -->|JSON Response| H[DRF Serializer]
        H -->|LLM Payload| I[External LLM]
        I -->|Analysis| E
        E -->|Game State Updates| G
    end
    
    subgraph Infrastructure [External Services]
        G -->|SSL| J[Railway PostgreSQL]
        G -->|Upload| K[Cloudinary CDN]
        I -->|API| L[OpenRouter]
    end
```

---

## 🛠️ 2. Technology Stack Detail

### 2.1 Backend Technologies

| Category | Technology | Version | Purpose | Justification |
|---|---|---|---|---|
| **Web Framework** | Django | 6.0.1 | Full-featured Python web framework | "Batteries included", excellent ORM, admin interface |
| **API Framework** | Django REST Framework | 3.16.1 | Robust API development | Authentication, serialization, viewsets, auto-docs |
| **Database ORM** | Django ORM | Built-in | Database modeling | Migrations via `manage.py migrate`, reproducible schema |
| **Database** | PostgreSQL | Managed (Railway) | Relational data | JSON support for snapshots, SSL, scalability, ACID |
| **HTTP Server** | Gunicorn | 23.0.0 | Production WSGI | Concurrent requests, pre-fork model |
| **Static Files** | whitenoise | 6.11.0 | Serve static files | No external dependency, development & production |
| **CORS** | django-cors-headers | 4.9.0 | Cross-origin handling | Configurable allowed origins |
| **Authentication** | JWT (simplejwt) | 5.5.1 | Stateless auth | Short-lived tokens (1h), refresh (7d), mobile-friendly |
| **LLM Integration** | OpenRouter | Custom | AI model aggregation | Multiple providers, cost-effective, fallback options |
| **Media** | Cloudinary + django-cloudinary-storage | 1.44.1/0.3.0 | Asset management | CDN, transformations, no local storage needed |
| **API Docs** | drf-yasg | 1.21.14 | Swagger generation | Single source of truth, interactive docs |

### 2.2 Frontend Technologies

| Category | Technology | Version | Purpose | Justification |
|---|---|---|---|---|
| **Framework** | Vue 3 | 3.5.24 | Reactive UI | Component-based, TypeScript support, composition API |
| **Language** | TypeScript | ~5.9.3 | Type safety | Better maintainability, IDE support, refactoring |
| **Build Tool** | Vite | 7.2.4 | Dev server & build | HMR, fast esbuild, optimized chunks |
| **Routing** | vue-router | 4.6.4 | Client routing | Nested routes, navigation guards |
| **State Management** | Pinia | Stores | Global state | Auth, progression, gamification state |
| **HTTP Client** | axios | 1.13.2 | API calls | Interceptors, error handling, timeout |
| **UI Library** | animate.css | 4.1.1 | Animations | Pre-built, lightweight |
| **Graphics** | three.js | 0.182.0 | 3D (mini-games) | WebGL standard, well-maintained |
| **Confetti** | canvas-confetti | 1.9.4 | Visual feedback | Lightweight, no dependencies |
| **Country Data** | country-list | 2.4.1 | User profiles | Complete country list with codes |
| **Icons** | material-design-icons-iconfont | 6.7.0 | UI icons | Standard icon set |

### 2.3 External Services

| Service | Purpose | Cost Model |
|---|---|---|
| **OpenRouter** | LLM aggregation (Bytedance + Gemini) | Free tier: $0.0036/par, Premium: $0.019/par |
| **Vercel** | Frontend hosting (CDN) | Free tier, global edge network |
| **Railway** | Backend hosting (PostgreSQL + API) | $5.00/mo fixed plan |
| **Cloudinary** | Media storage/transformations | Free tier, paid based on usage |

---

## 📁 3. Project Structure & Modules

### 3.1 Backend Module Organization

```
backend/cyberkids/
├── cyberkids/          # Django project config
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py     # Core configuration
│   ├── urls.py         # Root URLConf
│   ├── wsgi.py
│   └── requirements.txt
├── apps/               # Micro-applications (7 apps)
│   ├── simulation/     # RF-02: Social Engineering Game
│   │   ├── models.py   # Scenario, GameSession, ChatMessage, SensitivePattern
│   │   ├── views.py    # API endpoints (start, chat, resume, create_session)
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── management/
│   │   │   └── commands/
│   │   └── migrations/
│   ├── cyberUser/      # User Management & Auth
│   │   ├── models.py   # CyberUser, Country, RiskLevel, Preferences
│   │   ├── auth_backend.py  # JWTCustomAuthentication
│   │   ├── serializers.py
│   │   └──...
│   ├── progression/    # Points, Levels, Achievements
│   │   ├── models.py   # ProgressionLevel, CosmeticItem, UserInventory,
│   │   │                UserProgress, Achievement, UserAchievement, CreditTransaction
│   │   ├── services.py # AchievementService
│   │   └──...
│   ├── quiz/           # RF-03: Educational Quiz
│   │   ├── models.py   # AudienceSegment, RiskCategory, Quiz, QuizQuestion,
│   │   │                QuizAlternative, QuizHint, QuizSession, QuizAnswer
│   │   ├── views.py
│   │   └──...
│   ├── onboarding/     # Initial Risk Identification
│   │   ├── models.py   # OnboardingQuestion, AnswerOption, OnboardingResponse
│   │   ├── UserStatistic, GlobalStatistic
│   │   └──...
│   ├── pets/           # Virtual Pets
│   │   ├── models.py   # Pet, PetState, UserPet
│   │   └──...
│   ├── minigames/      # Additional Games
│   │   ├── models.py   # Minigame, SwipeQuestion, MinigameSession, SwipeResponse
│   │   └──...
│   └── [__init__.py, apps.py, ...]
├── manage.py           # Django entry point
├── Procfile           # Production process type
└── check_quiz.py      # Quiz verification script
```

### 3.2 Frontend Module Organization

```
frontend/cyberKids/
├── .vite/              # Vite cache
├── .vscode/            # IDE configuration
├── CHANGELOG_WORKLOG.md
├── README.md           # Frontend-specific docs
├── index.html          # HTML entry point
├── package.json        # Dependencies + scripts
├── package-lock.json   # Dependency lock
├── vite.config.ts      # Vite config (Vue plugin, aliases, chunking)
├── public/             # Static assets
├── scripts/            # Utility scripts
│   └── populate-questions.js
├── src/                # Source code
│   ├── api.config.ts   # BASE_URL → Railway production
│   ├── dto/            # TypeScript data transfer objects
│   ├── composables/    # Vue composition hooks (useAuth, useSimulation, etc.)
│   ├── components/     # Reusable UI components
│   │   ├── ChatMessage.vue
│   │   ├── ProgressBar.vue
│   │   ├── AchievementCard.vue
│   │   └──...
│   ├── config/         # Configuration files
│   ├── data/           # Static data
│   ├── directives/     # Vue custom directives
│   ├── pages/          # Page components
│   │   ├── SimulationPage.vue
│   │   ├── HistoryModePage.vue
│   │   ├── OnboardingPage.vue
│   │   └──...
│   ├── router/         # Vue Router configuration
│   ├── services/       # API service layer
│   │   ├── SimulationService.ts
│   │   ├── UserService.ts
│   │   ├── ProgressionService.ts
│   │   └──...
│   ├── stores/         # Pinia stores
│   │   ├── useAuthStore.ts
│   │   ├── useProgressionStore.ts
│   │   └──...
│   ├── style.css       # Global styles
│   ├── App.vue         # Root component
│   ├── main.ts         # App entry point
│   └── tsconfig*.json  # TypeScript configs
```

### 3.3 Key Databases Schemas (Summary)

#### simulation App
- **Scenario**: scenario_id, name, description, antagonist_goal, difficulty_level, base_points, threat_type, is_active
- **SensitivePattern**: pattern_id, name, regex_pattern, data_type, alert_message, severity
- **GameSession**: session_id, user, scenario, started_at, ended_at, status, points_earned, antagonist_attempts, points_awarded, scenario_snapshot, outcome, is_game_over, game_over_reason
- **ChatMessage**: message_id, session, role (user/antagonist/system), content, sent_at, is_dangerous, detected_pattern

#### cyberUser App
- **Country**: country_id, name, iso_code, language, is_active
- **RiskLevel**: risk_level_id, name, description, ai_difficult, points_multiplier
- **Preferences**: preference_id, receive_newsletters, dark_mode, volumes, pet_tts_volume, base_content, tone_instructions, age
- **CyberUser**: user_id, username, email, password, pet_id, cybercreds, created_at, last_login, is_active, avatar, preferences, country, risk_level
- **UserPet**: user_pet_id, user, pet, is_equipped, acquired_at

#### progression App
- **ProgressionLevel**: level_id, level_number, name, required_xp, cybercreds_reward, badge
- **CosmeticItem**: item_id, name, type (avatar/frame/bg/effect), description, image, cybercreds_cost, required_level, is_active
- **UserInventory**: inventory_id, user, item, acquired_at, is_equipped
- **CreditTransaction**: transaction_id, user, amount, transaction_type, description, reference_id, reference_type, created_at
- **UserProgress**: progress_id, user, current_level, current_xp, games_played, games_won, updated_at
- **Achievement**: achievement_id, name, description, category, icon, cybercreds_reward, xp_reward, requirement_type, requirement_value, is_hidden, is_active
- **UserAchievement**: user_achievement_id, user, achievement, unlocked_at, progress, is_claimed

#### quiz App
- **AudienceSegment**: segment_id, name, description, min_age, max_age, display_order, is_active
- **RiskCategory**: category_id, name, description, icon, display_order, is_active
- **Quiz**: quiz_id, segment, category, title, description, difficulty_level, base_points, image, time_limit_seconds, display_order, is_active, created_at, updated_at
- **QuizQuestion**: question_id, quiz, content, explanation, points, display_order, image_url
- **QuizAlternative**: alternative_id, question, content, is_correct, feedback, display_order
- **QuizHint**: hint_id, question, content, cost_points, display_order
- **QuizSession**: session_id, user, quiz, started_at, ended_at, points_earned, coins_earned, hints_used, status, time_spent_seconds, attempt_number, total_correct, total_answered, created_at, updated_at
- **QuizAnswer**: answer_id, session, question, selected_alternative, is_correct, hints_used_count, answered_at, time_spent_seconds

---

## 🔄 4. Core Execution Flows

### 4.1 Simulation Chat Flow (Complete)

#### Step-by-Step Execution

1. **User sends message**: Frontend → `POST /api/simulation/chat/`
   ```json
   { "session_id": 42, "message": "Hola" }
   ```

2. **Authentication**: DRF validates JWT → `request.user` is `CyberUser`

3. **Session Lookup**:
   - If `session_id` provided → get `GameSession.objects.get(session_id=...)`
   - If not → find user's last active session (`is_game_over is None`)
   - If no session → error `no_session_history`

4. **Permission Check**: Verify `session.user == user_obj`
   - If mismatch → `permission_denied` (403)

5. **Guard Clause**: If `session.is_game_over is not None` → `session_closed` (400)

6. **Persist User Message**:
   ```python
   user_msg = ChatMessage.objects.create(
       session=session, role='user', content=user_message
   )
   ```

7. **Load Chat History**:
   ```python
   messages = ChatMessage.objects.filter(session=session).order_by('sent_at')
   chat_history = [{'role': m.role, 'content': m.content} for m in messages]
   ```

8. **Prepare LLM Payload**:
   - Session ID, max_attempts (3), current_attempts_used
   - User context: username, country, age
   - Scenario context: threat_type, antagonist_goal, difficulty
   - Chat history array

9. **Call External LLM**:
   ```python
   response = requests.post(url, json=payload, timeout=30)
   llm_response = response.json()  # {reply, analysis{has_disclosure, ...}}
   ```

10. **Save Antagonist Message**:
    ```python
    ChatMessage.objects.create(
        session=session, role='antagonist', content=reply_text
    )
    ```

11. **Sensitive Pattern Check** (Server-side Safety Net):
    ```python
    patterns = SensitivePattern.objects.all()
    for p in patterns:
        if re.search(p.regex_pattern, user_msg.content):
            disclosure = True
            # Mark message as dangerous
    ```

12. **Game Logic Evaluation**:
    - **Disclosures**: `lives_remaining = 3 - count(is_dangerous messages)`
    - **Progress**: Increment `antagonist_attempts` when `is_user_evasion=True`
    - **Game Over Conditions**:
      - `limit_reached` → outcome='limit_reached' (max 10 user messages)
      - `lives_remaining <= 0` → outcome='failed' (3 disclosures)
      - `current_progress >= 3` → outcome='won' (3 safe evasions)

13. **Persist Session End** (if game over):
    - Set `is_game_over=True`, `outcome`, `game_over_reason`, `ended_at`
    - Calculate points with tiered multiplier
    - Award `cybercreds` (delta + farming reward)
    - Check achievements unlocking

14. **Return Response** to Frontend:
    ```json
    {
      "reply": "antagonist message",
      "session_id": 42,
      "game_state": {
        "lives_remaining": 2,
        "current_progress": 1,
        "is_game_over": false,
        "outcome": null
      },
      "disclosure": false,
      "points_earned": 0,
      "credits_awarded": 0
    }
    ```

### 4.2 Simulation Start Flow

1. User selects scenario on frontend
2. `POST /api/simulation/session/start-role/`
3. Backend finds available scenario (not yet won by user)
4. Creates `GameSession` with `scenario_snapshot`
5. Calls LLM backend for initial antagonist message
6. Saves first `ChatMessage` (antagonist)
7. Returns `{session_id, initial_message, resumed: false}`

### 4.3 Quiz Flow

1. User selects quiz → `GET /api/quiz/`
2. System returns available quizzes filtered by segment/category
3. User answers questions → `POST /api/quiz/answers/`
4. System validates answer against correct alternative
5. Updates `QuizSession` stats (correct/incorrect, hints used)
6. Awards coins/points on completion
7. Unlocks achievements based on progress

### 4.4 Onboarding Flow

1. User registers → creates `CyberUser` + `Preferences` + `Preferences.age`
2. Presents `OnboardingQuestion`s sequentially
3. User selects `AnswerOption` or provides open answer
4. Responses stored in `OnboardingResponse`
5. Calculates `risk_level` based on `risk_weight` sums
6. Assigns initial `RiskLevel` and awards default pet

---

## 🧪 5. Tests & Quality Assurance

### 5.1 Backend Tests

**Test Files Located**:
- `apps/simulation/tests_chat.py` - Chat endpoint logic, game flow
- `apps/simulation/tests_llm_flow.py` - LLM integration flow

**Test Coverage Areas**:
- Session creation and management
- Chat message persistence
- Game logic (lives, progress, game over conditions)
- Sensitive pattern detection
- Point calculation and awards
- Achievement unlocking
- Quiz session management
- Onboarding response handling

**Running Tests**:
```bash
cd backend/cyberkids
python manage.py test          # Run all Django tests
# Specific:
python -m pytest apps/simulation/tests_chat.py -v
python -m pytest apps/simulation/tests_llm_flow.py -v
```

### 5.2 Manual Verification Steps

From `INTEGRATION_DOCS.md`:

1. **Create Scenarios** (admin):
   - Login: admin/admin
   - Go to: https://juliojc.pythonanywhere.com/admin/
   - Create 6 scenarios using `ESCENARIOS_MANUAL.txt` data

2. **Test Flow**:
   - Login in frontend
   - Go to "Modo Historia" (History Mode)
   - Select an island/scenario
   - Chat with antagonist
   - Test winning (resist 3 attempts without revealing data)
   - Test losing (reveal sensitive data)

3. **Troubleshooting**:
   - `401 Unauthorized`: Verify JWT token in localStorage
   - `Chat no responde`: Check GEMINI_API_KEY in backend .env
   - `504 Gateway Timeout`: LLM response >10s, consider migration
   - `Escenarios no aparecen`: Run `populate_scenarios`

### 5.3 Acceptance Criteria for Technical Closure

| Criterion | Description | Status |
|---|---|---|
| **API Contract** | All endpoints documented via drf-yasg/Swagger | ✅ Implemented |
| **Authentication** | JWT flow works end-to-end | ✅ Tested |
| **Simulation Flow** | Start→Chat→Game Over sequence functional | ✅ Verified |
| **Safety Patterns** | Sensitive data detection active | ✅ Regex + LLM analysis |
| **Progression** | Points, levels, achievements functional | ✅ Implemented |
| **Media Handling** | Cloudinary uploads/display working | ✅ Configured |
| **Responsive UI** | Mobile-friendly Vue interface | ✅ Vue 3 + Vite |
| **Environment Parity** | Dev vs Production config consistent | ✅ env.vars pattern |

### 5.4 Test Commands Summary

```bash
# Backend
cd backend/cyberkids
python manage.py test                  # All tests
python manage.py test apps.simulation  # Simulation app only
python -m pytest                      # pytest suite

# Frontend  
cd frontend/cyberKids
npm test                               # Vitest unit tests
npm run test:unit                      # Unit test suite
npm run test:e2e                       # End-to-end tests

# Manual
# From Integration docs:
# - Create scenarios in Django Admin
# - Test win/lose conditions
# - Verify disclosures detection
# - Check points/awards calculation
```

---

## 🚀 6. Development & Feature Addition Guide

### 6.1 Adding a New Feature - Step-by-Step

#### Step 1: Define Requirements
- Identify what the feature does
- Determine which module/app it belongs to
- Define API endpoints needed (backend) or UI components (frontend)

#### Step 2: Backend Implementation

**Example: Adding a new mini-game**

1. **Create models** (`apps/minigames/models.py`):
   ```python
   class NewGame(models.Model):
       name = models.CharField(max_length=100)
       type = models.CharField(max_length=50)
       description = models.TextField()
       base_points = models.IntegerField(default=50)
       is_active = models.BooleanField(default=True)
   ```

2. **Create serializers** (`apps/minigames/serializers.py`):
   ```python
   class NewGameSerializer(serializers.ModelSerializer):
       class Meta:
           model = NewGame
           fields = '__all__'
   ```

3. **Create views** (`apps/minigames/views.py`):
   ```python
   @api_view(['GET'])
   @permission_classes([IsAuthenticatedOrReadOnly])
   def new_game_list(request):
       games = NewGame.objects.filter(is_active=True)
       serializer = NewGameSerializer(games, many=True)
       return Response(serializer.data)
   ```

4. **Add URLs** (`apps/minigames/urls.py`):
   ```python
   urlpatterns = [
       path('games/', new_game_list, name='new_game_list'),
   ]
   ```

5. **Update root URLs** (`cyberkids/urls.py`):
   ```python
   path('api/minigames/', include('apps.minigames.urls')),
   ```

#### Step 3: Frontend Implementation

1. **Create API service** (`frontend/cyberKids/src/services/NewGameService.ts`):
   ```typescript
   import axios from 'axios';
   
   const API_BASE = import.meta.env.VITE_API_BASE_URL;
   
   export const getNewGames = async () => {
     const response = await axios.get(`${API_BASE}/api/minigames/games/`);
     return response.data;
   };
   ```

2. **Create composable** (`frontend/cyberKids/src/composables/useNewGame.ts`):
   ```typescript
   import { ref } from 'vue';
   import { getNewGames } from '@/services/NewGameService';
   
   export const useNewGame = () => {
     const games = ref([]);
     const loading = ref(false);
     
     const loadGames = async () => {
       loading.value = true;
       try {
         games.value = await getNewGames();
       } finally {
         loading.value = false;
       }
     };
     
     return { games, loading, loadGames };
   };
   ```

3. **Create UI component** (`frontend/cyberKids/src/components/NewGameCard.vue`):
   ```vue
   <template>
     <div class="new-game-card" v-for="game in games" :key="game.quiz_id">
       <h3>{{ game.name }}</h3>
       <p>{{ game.description }}</p>
       <button @click="startGame(game)">Jugar</button>
     </div>
   </template>
   
   <script setup>
   import { useNewGame } from '@/composables/useNewGame';
   import { onMounted } from 'vue';
   
   const { games, loading } = useNewGame();
   onMounted(loadGames);
   </script>
   ```

4. **Add page/router** (`frontend/cyberKids/src/pages/NewGamePage.vue` + `router/index.ts`)

#### Step 4: Database Migrations

```bash
cd backend/cyberkids
python manage.py makemigrations apps.minigames
python manage.py migrate
```

#### Step 5: Environment Configuration

Add any new env variables to:
- `backend/cyberkids/.env.example`
- `frontend/cyberKids/.env.local` (if needed)

#### Step 6: Testing

```bash
# Backend
python manage.py test

# Frontend
npm test

# Manual
# Test the new feature end-to-end
```

### 6.2 Adding a New Scenario (Simulation)

1. **Add to Database** (Django Admin or management command):
   - Go to `/admin/` with superuser
   - Add new `Scenario` record
   - Fields: name, description, antagonist_goal, difficulty_level, base_points, threat_type, is_active

2. **Or via Management Command** (if automated):
   ```bash
   python manage.py populate_scenarios
   ```

3. **Test**:
   - Login to frontend
   - Select new scenario from history mode
   - Verify flow works end-to-end

### 6.3 Adding a New Quiz Question

1. **Via Django Admin**:
   - Navigate to Quiz section
   - Add new `QuizQuestion`
   - Add `QuizAlternative`s with correct/incorrect flags
   - Add optional `QuizHint`

2. **Or via Script** (from `check_quiz.py` or `populate-questions.js`):
   ```bash
   # Check quiz consistency
   python backend/cyberkids/check_quiz.py
   ```

3. **Verify**:
   - Frontend displays question correctly
   - Answer validation works
   - Points/coins awarded on completion

### 6.4 Adding a New Achievement

1. **Define in Models** (`apps/progression/models.py`):
   ```python
   # Add new Achievement record
   Achievement.objects.create(
       name="New Achievement",
       description="Description of what user did",
       category="simulation",
       cybercreds_reward=100,
       xp_reward=50,
       requirement_type="count",
       requirement_value=5,  # e.g., win 5 simulations
       is_active=True
   )
   ```

2. **Check Trigger** (`apps/progression/services.py`):
   - `AchievementService.on_simulation_completed()` checks achievements
   - Ensure logic covers new achievement condition

3. **Test**:
   - Complete the required action
   - Verify achievement unlocks
   - Check cybercreds/xp awarded

### 6.5 Adding a New Sensitive Pattern

1. **Via Django Admin**:
   - Navigate to simulation app
   - Add new `SensitivePattern`
   - Fields: name, regex_pattern, data_type, alert_message, severity

2. **Patterns Already Implemented** (check `ESCENARIOS_MANUAL.txt` or migration files):
   - CCN numbers
   - Passwords
   - Personal addresses
   - Phone numbers
   - Email addresses

3. **Test**:
   - Send pattern-matched message in chat
   - Verify `is_dangerous=True` flag
   - Verify lives decrease

### 6.6 Deployment Checklist

Before deploying new features:

```bash
# 1. Code quality
cd backend/cyberkids
python manage.py check
python manage.py migrate --check

# 2. Run tests
python manage.py test
npm test

# 3. Verify environment
cat backend/cyberkids/.env.example  # Check all vars present
cat frontend/cyberKids/.env.local    # Check VITE_API_BASE_URL

# 4. Build frontend
cd frontend/cyberKids
npm run build

# 5. Check API docs
# Visit: http://localhost:8000/api/docs/ (drf-yasg)

# 6. Commit & push
git add .
git commit -m "feat: add new feature description"
git push origin main

# 7. Deploy (handled by Railway/Vercel auto-deploy)
```

### 6.7 Code Style & Conventions

**Backend (Python/Django)**:
- Follow PEP 8 style guide
- Use type hints where beneficial
- Docstrings for all functions/classes
- Snake_case for function/variable names
- UPPER_CASE for constants
- English comments (despite Spanish README)
- Django ORM patterns (querysets, not raw SQL)
- DRF serializers for API responses
- Meaningful variable names over single letters

**Frontend (Vue/TypeScript)**:
- Composition API (`<script setup>`)
- TypeScript strict mode
- PascalCase for components, camelCase for functions
- `api/` prefix for service functions
- Vue 3 `<script setup>` pattern
- ESLint + Prettier configured
- Descriptive component names (PascalCase)
- Store state in Pinia, not component state

**Git Commit Messages**:
```
feat: add new mini-game module
fix: resolve LLM timeout issue
docs: update API reference
style: format code with black
refactor: simplify chat logic
```

---

## 📦 7. Deployment & Environment Configuration

### 7.1 Production Environment Variables

**Backend** (`backend/cyberkids/.env`):
```
GEMINI_API_KEY=your_gemini_key_here
SECRET_KEY=django-insecure-change-this-in-production
CLOUDINARY_CLOUD_NAME=dsvynqyq5
CLOUDINARY_API_KEY=537782675375588
CLOUDINARY_API_SECRET=9tbhQfQOxFjU1Xb-yZZiyXvM72I
DATABASE_URL=postgres://... (Railway injects automatically)
ALLOWED_HOSTS=cyberdojo-production.up.railway.app,localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=https://cyberdojo-flame.vercel.app,http://localhost:5173
```

**Frontend** (`frontend/cyberKids/.env.local`):
```
VITE_API_BASE_URL=https://cyberdojo-production.up.railway.app/api
```

### 7.2 Platform Configuration

**Railway (Backend)**:
- PostgreSQL service auto-connected
- Environment variables injected automatically
- Custom domain: `cyberdojo-production.up.railway.app`
- Gunicorn as WSGI entry point
- whitenoise for static files

**Vercel (Frontend)**:
- GitHub repository integration
- Automatic deployments on push
- Edge CDN global distribution
- `VITE_API_BASE_URL` env var configured in dashboard
- Production build from `npm run build`

### 7.3 Local vs Production Parity

| Setting | Local Development | Production |
|---|---|---|
| **Database** | SQLite (default) or PostgreSQL with DATABASE_URL | PostgreSQL Railway (SSL required) |
| **API Base URL** | `http://127.0.0.1:8000/api` | `https://cyberdojo-production.up.railway.app/api` |
| **CORS Origins** | `http://localhost:5173`, `http://127.0.0.1:8000` | Production domain + vercel.app |
| **Debug Mode** | `DEBUG = True` | `DEBUG = False` |
| **Static Files** | Django development server | whitenoise + CDN |
| **LLM Calls** | Real OpenRouter API | Real OpenRouter API |
| **Media Storage** | Local or Cloudinary | Cloudinary CDN only |

### 7.4 Migration Management

```bash
# Create migration for changes
cd backend/cyberkids
python manage.py makemigrations <app_name>

# Apply migration
python manage.py migrate

# Show pending migrations
python manage.py showmigrations

# Squash migrations (if needed for history)
python manage.py squashmigrations <app_name> <migration_name>
```

---

## 📊 8. Unit Economics & Business Model

### 8.1 Pricing Structure (from README)

| Plan | Monthly Price | Features |
|---|---|---|
| **Free** | $0.00 | 20 games/month, limited messages, basic access |
| **Pro** | $4.99 USD | Unlimited games, full access, all scenarios, priority support |

### 8.2 Cost Breakdown (Monthly)

| Component | Cost | Notes |
|---|---|---|
| Railway (backend) | $5.00 | Fixed plan, includes PostgreSQL, bandwidth |
| Vercel (frontend) | $0.00 | Free tier, global CDN |
| OpenRouter LLM (free users) | $0.077 | 20 games/month avg |
| OpenRouter LLM (premium) | $0.955 | 50 games/month avg |
| Cloudinary | ~$5-50 | Media storage/bandwidth depending on usage |
| **Total** | **$5.08 - $5.96** | Base infrastructure cost |

### 8.3 Unit Economics

| Metric | Value |
|---|---|
| LLM tokens/input avg | 2,200 tokens/petición |
| LLM tokens/output avg | 450 tokens/petición |
| Messages per game | 12 messages max |
| CPM (free user, 20 games/mo) | $0.077 USD |
| CPM (premium user, 50 games/mo) | $0.955 USD |
| Gross margin (Pro plan) | 80.7% |
| **1,000 free users/mo** | **<$80 USD total** |

### 8.4 Revenue Projections

| Users | Plan | Monthly Revenue | Monthly Cost | Profit |
|---|---|---|---|---|
| 100 | Mix (80 free, 20 pro) | $99.80 | ~$8.00 | ~$91.80 |
| 1,000 | Mix (800 free, 200 pro) | $998.00 | ~$80.00 | ~$918.00 |
| 10,000 | Mix (8,000 free, 2,000 pro) | $9,980.00 | ~$800.00 | ~$9,180.00 |

---

## 🛠️ 9. Common Operations & Troubleshooting

### 9.1 Daily Development Operations

```bash
# Start backend
cd backend/cyberkids
source venv/bin/activate      # Activate virtualenv
python manage.py runserver    # http://127.0.0.1:8000

# Start frontend (different terminal)
cd frontend/cyberKids
npm run dev                   # http://localhost:5173

# Run tests
cd backend/cyberkids
python manage.py test

# Frontend tests
cd frontend/cyberKids
npm test                      # Vitest
npm run test:unit             # Unit tests

# Build frontend for production
cd frontend/cyberKids
npm run build

# Check API documentation
# Visit: http://127.0.0.1:8000/api/docs/
```

### 9.2 Common Errors & Solutions

| Error | Cause | Solution |
|---|---|---|
| `401 Unauthorized` | Missing/expired JWT token | Refresh token, re-authenticate, check localStorage |
| `504 Gateway Timeout` | LLM response >10s (free plan) | Optimize prompt, upgrade plan, add caching |
| `Chat no responde` | Invalid GEMINI_API_KEY | Check .env file, verify key is valid |
| `504 Gateway Timeout` | LLM response >10s in Vercel serverless | Consider migrating LLM microservice to Railway |
| `Error de conexión al API` | Wrong VITE_API_BASE_URL | Update .env.local with correct production URL |
| `Escenarios no aparecen` | Scenario not populated | Run `python manage.py populate_scenarios` |
| `404 Not Found` | Wrong endpoint URL | Check drf-yasg docs at `/api/docs/` |
| `CSRF Failed` | Missing CSRF token | Include CSRF token in POST requests |
| `SQLite not suitable` | Production without PostgreSQL | Set DATABASE_URL env var or use Railway |

### 9.3 Debug & Logging

**Backend Logging** (`backend/cyberkids/logging`):
- All views use `logger = logging.getLogger(__name__)`
- Key logs: payload sent, LLM response, game state changes, errors
- Log level: INFO for normal operation, ERROR for failures

**Frontend Debugging**:
- Vue DevTools browser extension
- Axios request/response interceptors
- `console.log` in components (filtered in production)
- Vite terminal output (colored, HMR updates)

### 9.4 Performance Optimization

| Area | Optimization |
|---|---|
| **LLM Calls** | Cache responses, reduce payload size, use free tier for non-critical |
| **Database** | Index frequently queried fields, use `select_related`/`prefetch_related` |
| **Frontend** | Code splitting (Vite), lazy load components, optimize images via Cloudinary |
| **API Responses** | DRF pagination (PageNumberPagination, page_size=20), selective fields |
| **Media** | Cloudinary automatic format/quality optimization, responsive images |

### 9.5 Security Checklist

- [ ] JWT tokens have 1h expiration, refresh 7d
- [ ] CORS restricted to known origins
- [ ] CSRF tokens required for state-changing POST requests
- [ ] Sensitive pattern regex tested against edge cases
- [ ] LLM responses validated before display
- [ ] Input sanitization on all user inputs
- [ ] Rate limiting: MAX_ATTEMPTS=3, MAX_USER_MESSAGES=10
- [ ] HTTPS everywhere (production)
- [ ] Passwords hashed with Django make_password
- [ ] No secrets in client-side code
- [ ] Environment variables never committed to git

---

## 📈 10. Roadmap & Future Features

### 10.1 Current Phase (Completed)
- ✅ MVP with simulation, quiz, onboarding, pets
- ✅ JWT authentication
- ✅ Cloudinary media handling
- ✅ Production deployment (Railway + Vercel)
- ✅ API documentation (drf-yasg)

### 10.2 Phase 2 - Monetization (Planned)
- 🔄 Plan CyberDOJO Pro implementation
- 🔄 Gemini 2.5 Flash integration (premium features)
- 🔄 Parent dashboard panel
- 🔄 Payment gateway integration (Stripe/PayPal)
- 🔄 Advanced analytics & reporting

### 10.3 Phase 3 - Institutional (Planned)
- 📋 Teacher dashboard
- 📋 Student progress tracking
- 📋 Moodle/LMS integration
- 📋 B2B licensing agreements
- 📋 Multi-tenant capability

### 10.4 Phase 4 - Global Scaling (Planned)
- 🌍 Multi-language support (i18n)
- 🌍 API pública para socios
- 🌍 New scenarios/countries
- 🌍 Institutional agreements (INCIBE, ENISA)
- 🌍 Scalability improvements (horizontal scaling)

### 10.5 Technical Debt & Improvements
- [ ] Replace external LLM with self-hosted model for cost control
- [ ] Implement user session timeout/cleanup
- [ ] Add comprehensive end-to-end tests (Cypress)
- [ ] Code coverage targets (80%+)
- [ ] Dockerize both frontend and backend
- [ ] Implement feature flags for gradual rollout
- [ ] Add accessibility (WCAG 2.1) compliance
- [ ] Performance budgeting (page load < 2s)

---

## 🎯 11. Quick Start for New Developers

### 11.1 First-Time Setup (15 minutes)

```bash
# 1. Clone repository
git clone https://github.com/dev1d123/CyberDOJO.git
cd CyberDOJO

# 2. Backend setup
cd backend/cyberkids
python -m venv venv
source venv/bin/activate           # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Environment config
cp .env.example .env
# Edit .env with your GEMINI_API_KEY, etc.

# 4. Database
python manage.py migrate

# 5. Seed data
python manage.py populate_scenarios
python manage.py seed_initial_data

# 6. Create admin
python manage.py createsuperuser

# 7. Start development
python manage.py runserver          # Port 8000

# 8. Frontend (new terminal)
cd frontend/cyberKids
npm install
npm run dev                        # Port 5173

# 9. Test the application
# - Register new user
# - Try onboarding flow
# - Test simulation chat
# - Verify quiz functionality
```

### 11.2 Key Files to Review First

1. `backend/cyberkids/settings.py` - Core configuration
2. `backend/cyberkids/apps/simulation/views.py` - Main game flow
3. `frontend/cyberKids/src/api.config.ts` - API base URL
4. `frontend/cyberKids/src/components/SimulationPage.vue` - Chat UI
5. `INTEGRATION_DOCS.md` - Integration guide
6. `README.md` - Project overview

### 11.3 First Pull Request Template

```markdown
# Description
Brief description of the change

# Type
feat | fix | docs | style | refactor | test | chore

# Related Issues
Fixes #issue-number (if applicable)

# Testing
- [ ] Backend tests pass
- [ ] Frontend tests pass
- [ ] Manual testing performed
- [ ] No breaking changes

# Checklist
- [ ] Code follows project style
- [ ] Documentation updated
- [ ] Environment variables updated (if needed)
- [ ] API docs reflect changes
- [ ] Changelog entry added
```

---

## 📄 12. Appendix & References

### 12.1 Key Reference Documents

| Document | Path | Purpose |
|---|---|---|
| **Project README** | `README.md` | Overview, demo URLs, quick start |
| **Integration Docs** | `INTEGRATION_DOCS.md` | End-to-end flow, testing, troubleshooting |
| **API Reference** | `drf-yasg` at `/api/docs/` | Interactive API documentation |
| **Requirements** | `backend/cyberkids/requirements.txt` | Python dependencies |
| **Frontend Pack** | `frontend/cyberKids/package.json` | Node dependencies |
| **Scenario Data** | `backend/cyberkids/apps/simulation/ESCENARIOS_MANUAL.txt` | Simulation scenarios |
| **License** | `LICENSE` | MIT License |
| **Git History** | `git log` | Commit history, recent changes |

### 12.2 Useful Links

- **Backend API Docs**: `http://localhost:8000/api/docs/` (local) or `https://cyberdojo-production.up.railway.app/api/docs/` (prod)
- **Frontend Demo**: `https://cyber-dojo-flame.vercel.app`
- **Backend API**: `https://cyberdojo-production.up.railway.app`
- **Django Admin**: `https://juliojc.pythonanywhere.com/admin/` (external)
- **OpenRouter Docs**: https://openrouter.ai/docs
- **Vercel Docs**: https://vercel.com/docs
- **Railway Docs**: https://railway.dev/docs

### 12.3 Technology References

- **Django Documentation**: https://docs.djangoproject.com/
- **DRF Documentation**: https://www.django-rest-framework.org/
- **Vue 3 Guide**: https://vuejs.org/guide/introduction.html
- **Vite Docs**: https://vitejs.dev/guide/
- **TypeScript Handbook**: https://www.typescriptlang.org handbook
- **OpenRouter API**: https://openrouter.ai/docs
- **Cloudinary Docs**: https://cloudinary.com/documentation

### 12.4 Project Statistics

| Metric | Value |
|---|---|
| **Total Python Files** | ~45+ across 7 apps |
| **Total Vue Components** | ~30+ in src/components/ |
| **Database Tables** | 20+ models across all apps |
| **API Endpoints** | ~40+ DRF endpoints |
| **LLM Calls per Game** | ~8-12 messages average |
| **Test Files** | 2 main test files in simulation app |
| **Environment Vars** | 15+ critical variables |
| **Cloudinary Assets** | Avatars, pets, badges, sprites |
| **Git Commits** | ~35+ commits (project history) |

---

## 🙋 13. Getting Help

### 13.1 Support Channels

1. **Code Review**: Open a PR, tag maintainers
2. **Issues**: GitHub Issues for bugs/feature requests
3. **Documentation**: Check `README.md` and `INTEGRATION_DOCS.md` first
4. **API Docs**: Visit `/api/docs/` for endpoint details
5. **Debug**: Check backend logs and browser console

### 13.2 Common Debug Commands

```bash
# Check Python environment
python --version
pip list | grep Django

# Check Node environment
node --version
npm --version

# Test database connection
cd backend/cyberkids
python manage.py check

# Migrate status
python manage.py showmigrations

# API health
curl -X GET http://localhost:8000/api/simulation/active/

# Frontend build test
cd frontend/cyberKids
npm run build

# Run specific test
cd backend/cyberkids
python manage.py test apps.simulation.tests_chat
```

### 13.3 Contribution Guidelines

1. **Fork the repository**
2. **Create a branch**: `git checkout -b feature/nombre-descriptivo`
3. **Make changes** following project conventions
4. **Run tests**: `python manage.py test && npm test`
5. **Commit**: `git commit -m "feat: descriptive message"`
6. **Push**: `git push origin feature/nombre-descriptivo`
7. **Open PR**: Describe changes, relate to issues, request review

### 13.4 Code of Conduct

- respect all users and contributors
- constructive feedback only
- no discriminatory language or behavior
- respect diverse backgrounds and perspectives
- keep discussions focused on project goals

---

*CyberDOJO Project Documentation*
*Generated for: Trabajo Final - Gestión de Proyecto de Software*
*Date: 2026-12-13*
*Contact: Julio Chura (project owner)*