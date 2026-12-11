CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap');

:root {
    --app-accent: #7c3aed;
    --app-accent-secondary: #0891b2;
    --app-radius: 18px;
    --app-shadow: 0 12px 32px rgba(15, 23, 42, 0.08);
    --app-transition: 180ms ease;
}

html,
body,
[class*="css"],
.stApp {
    font-family: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.stApp {
    background-color: #F8FAFC;
    background-image:
        radial-gradient(circle at 5% 0%, rgba(124, 58, 237, 0.10), transparent 28rem),
        radial-gradient(circle at 95% 8%, rgba(8, 145, 178, 0.08), transparent 26rem);
    color-scheme: light;
}

.block-container {
    max-width: 1120px;
    padding-top: 2.2rem;
    padding-bottom: 8.5rem;
    animation: appFadeSlideIn 420ms ease-out both;
}

h1,
h2,
h3,
h4 {
    font-family: 'Space Grotesk', 'Inter', system-ui, sans-serif !important;
    letter-spacing: -0.025em;
}

h1 {
    font-size: clamp(1.55rem, 2.8vw, 1.95rem) !important;
    line-height: 1.12 !important;
    margin-bottom: 0.3rem !important;
}

h1::after {
    content: "";
    display: block;
    width: 3.4rem;
    height: 4px;
    margin-top: 0.45rem;
    border-radius: 999px;
    background: linear-gradient(90deg, var(--app-accent), var(--app-accent-secondary));
    animation: appSlideIn 500ms ease-out 120ms both;
}

h2,
h3 {
    margin-top: 0.4rem;
}

.stCaption,
[data-testid="stCaptionContainer"] {
    line-height: 1.55;
}

[data-testid="stSidebar"] {
    border-right: 1px solid rgba(124, 58, 237, 0.14);
    box-shadow: 8px 0 32px rgba(15, 23, 42, 0.04);
}

[data-testid="stSidebar"] .block-container {
    animation: none;
    padding-top: 1.4rem;
    padding-bottom: 1.5rem;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    font-size: 1.15rem !important;
}

[data-testid="stSidebar"] [data-testid="stCodeBlock"] {
    border-radius: 10px;
}

[data-testid="stChatMessage"] {
    position: relative;
    display: flex;
    align-items: flex-start;
    gap: 0.8rem;
    width: fit-content;
    max-width: 88%;
    margin: 0.6rem 0;
    padding: 0.85rem 1rem;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    background: #F1F5F9;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
    animation: appFadeSlideIn 320ms ease-out both;
    transition: border-color var(--app-transition), box-shadow var(--app-transition), transform var(--app-transition);
}

[data-testid="stChatMessage"]:hover {
    border-color: #CBD5E1;
    box-shadow: 0 10px 26px rgba(15, 23, 42, 0.08);
    transform: translateY(-1px);
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    line-height: 1.62;
}

[data-testid="stChatMessage"] a {
    text-underline-offset: 3px;
}

[data-testid="stChatMessage"] h3 {
    font-size: 1.15rem !important;
}

[data-testid="stChatMessage"] hr {
    margin: 1.1rem 0;
}

button {
    border-radius: 12px !important;
    transition: transform var(--app-transition), box-shadow var(--app-transition), border-color var(--app-transition), background-color var(--app-transition);
}

button:hover:not(:disabled) {
    transform: translateY(-1px);
    box-shadow: 0 8px 20px rgba(124, 58, 237, 0.14);
}

button:active:not(:disabled) {
    transform: translateY(0);
}

button:focus-visible,
a:focus-visible,
textarea:focus-visible,
input:focus-visible,
[role="button"]:focus-visible {
    outline: 3px solid rgba(124, 58, 237, 0.35) !important;
    outline-offset: 2px;
}

button[kind="primary"],
[data-testid="stBaseButton-primary"] {
    background: linear-gradient(90deg, var(--app-accent), #6d28d9) !important;
}

[data-testid="stSidebar"] button {
    min-height: 2.65rem;
}

[data-testid="stChatInput"] {
    border-radius: var(--app-radius);
    box-shadow: var(--app-shadow);
}

[data-testid="stChatInput"] textarea {
    font-family: 'Inter', system-ui, sans-serif;
}

[data-testid="stChatInput"]:focus-within {
    box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.15), var(--app-shadow);
}

/* Explicit, readable chat input */
.stApp [data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 16px !important;
    box-shadow: 0 10px 28px rgba(15, 23, 42, 0.10) !important;
}

.stApp [data-testid="stChatInput"] > div {
    background-color: #FFFFFF !important;
    border-color: #CBD5E1 !important;
    border-radius: 14px !important;
}

.stApp [data-testid="stBottom"] {
    background-color: #F8FAFC !important;
    border-top: 1px solid #E2E8F0 !important;
    box-shadow: 0 -10px 28px rgba(15, 23, 42, 0.04) !important;
}

.stApp [data-testid="stBottom"] > div,
.stApp [data-testid="stBottomBlockContainer"] {
    background-color: transparent !important;
}

.stApp [data-testid="stChatInput"]:focus-within {
    border-color: #6D28D9 !important;
    box-shadow: 0 0 0 3px rgba(109, 40, 217, 0.16), 0 10px 28px rgba(15, 23, 42, 0.10) !important;
}

.stApp [data-testid="stChatInput"] textarea,
.stApp [data-testid="stChatInputTextArea"] textarea {
    background-color: transparent !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    caret-color: #6D28D9 !important;
    font-family: 'Inter', system-ui, sans-serif;
}

.stApp [data-testid="stChatInput"] textarea::placeholder,
.stApp [data-testid="stChatInputTextArea"] textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

.stApp [data-testid="stChatInputSubmitButton"] {
    background-color: #6D28D9 !important;
    border: 0 !important;
    border-radius: 12px !important;
    color: #FFFFFF !important;
}

.stApp [data-testid="stChatInputSubmitButton"] svg,
.stApp [data-testid="stChatInputSubmitButton"] svg path {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

.stApp [data-testid="stChatInputSubmitButton"]:hover:not(:disabled) {
    background-color: #5B21B6 !important;
}

.stApp [data-testid="stChatInputSubmitButton"]:disabled {
    background-color: #A78BFA !important;
    opacity: 1 !important;
}

.stApp [data-testid="stChatInputFileUploadButton"] {
    color: #6D28D9 !important;
}

.stApp [data-testid="stChatInputFileUploadButton"] svg {
    fill: #6D28D9 !important;
    color: #6D28D9 !important;
}

[data-testid="stExpander"],
[data-testid="stAlert"],
[data-testid="stImage"],
[data-testid="stVideo"] {
    border-radius: var(--app-radius);
    overflow: hidden;
}

[data-testid="stExpander"] {
    border-color: rgba(124, 58, 237, 0.15);
    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
}

[data-testid="stAlert"] {
    animation: appFadeSlideIn 260ms ease-out both;
}

[data-testid="stImage"] img,
[data-testid="stVideo"] video {
    border-radius: 14px;
}

[data-testid="stSpinner"] {
    animation: appFadeSlideIn 240ms ease-out both;
}

.stDivider,
[data-testid="stDivider"] {
    margin-top: 0.9rem;
    margin-bottom: 0.9rem;
}

footer {
    visibility: hidden;
}

/* -----------------------------------------
   Readable light main content
   Scoped to .stMain so the dark sidebar and chat input keep their design.
   ----------------------------------------- */

.stApp .stMain {
    background-color: #F8FAFC !important;
    color: #334155 !important;
    -webkit-text-fill-color: #334155;
    opacity: 1 !important;
}

.stApp .stMain .block-container {
    color: #334155 !important;
    -webkit-text-fill-color: #334155;
    opacity: 1 !important;
}

/* Headings */
.stApp .stMain h1,
.stApp .stMain h2,
.stApp .stMain h3,
.stApp .stMain h4,
.stApp .stMain [data-testid="stHeading"] {
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

.stApp .stMain h1 {
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
}

.stApp .stMain h3 {
    margin-top: 0.2rem !important;
    font-size: 1.35rem !important;
}

/* Primary, secondary, chat, and generated content */
.stApp .stMain p,
.stApp .stMain li,
.stApp .stMain [data-testid="stMarkdownContainer"],
.stApp .stMain [data-testid="stMarkdownContainer"] p,
.stApp .stMain [data-testid="stMarkdownContainer"] li {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
    opacity: 1 !important;
}

/* Chat history panel */
.stApp .stMain .st-key-chat_history {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 18px !important;
    padding: 0.9rem 1rem 1rem !important;
    box-shadow: 0 12px 32px rgba(15, 23, 42, 0.06) !important;
}

/* Default assistant bubble (left aligned) */
.stApp .stMain [data-testid="stChatMessage"] {
    align-items: flex-start;
    width: fit-content;
    max-width: 88%;
    margin-left: 0;
    margin-right: auto;
    background-color: #F1F5F9 !important;
    border: 1px solid #E2E8F0 !important;
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
}

/* User bubble (right aligned) */
.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    flex-direction: row-reverse;
    margin-left: auto;
    margin-right: 0;
    background-color: #EDE9FE !important;
    border-color: #DDD6FE !important;
}

.stApp .stMain [data-testid="stChatMessage"] p,
.stApp .stMain [data-testid="stChatMessage"] li,
.stApp .stMain [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
.stApp .stMain [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
.stApp .stMain [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li {
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
    opacity: 1 !important;
}

.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) p,
.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) li,
.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) span,
.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stMarkdownContainer"],
.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stMarkdownContainer"] p,
.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stMarkdownContainer"] li {
    color: #312E81 !important;
    -webkit-text-fill-color: #312E81 !important;
    opacity: 1 !important;
}

.stApp .stMain [data-testid="stChatMessageAvatarUser"],
.stApp .stMain [data-testid="stChatMessageAvatarAssistant"] {
    flex: 0 0 auto;
    border-radius: 999px;
    box-shadow: 0 3px 10px rgba(15, 23, 42, 0.12);
}

/* Message timestamps */
.stApp .stMain [data-testid="stChatMessage"] [data-testid="stCaptionContainer"] {
    margin-top: 0.45rem;
    font-size: 0.72rem;
    line-height: 1.2;
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stCaptionContainer"],
.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stCaptionContainer"] p,
.stApp .stMain [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stCaptionContainer"] span {
    color: #4C1D95 !important;
    -webkit-text-fill-color: #4C1D95 !important;
}

/* Empty state */
.stApp .stMain .chat-empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 250px;
    padding: 0.75rem;
    text-align: center;
}

.stApp .stMain .chat-empty-icon {
    display: grid;
    place-items: center;
    width: 3rem;
    height: 3rem;
    margin-bottom: 0.55rem;
    border-radius: 16px;
    background: linear-gradient(135deg, #EDE9FE, #E0F2FE);
    box-shadow: inset 0 0 0 1px rgba(109, 40, 217, 0.12);
    font-size: 1.5rem;
}

.stApp .stMain .chat-empty-state h3 {
    margin: 0 !important;
    font-size: 1.2rem !important;
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
}

.stApp .stMain .chat-empty-state p {
    max-width: 34rem;
    margin: 0.3rem auto 0.65rem !important;
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
    font-size: 0.9rem;
}

.stApp .stMain .chat-empty-hints {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.4rem;
}

.stApp .stMain .chat-empty-hints span {
    display: inline-block;
    padding: 0.3rem 0.65rem;
    border: 1px solid #E2E8F0;
    border-radius: 999px;
    background-color: #F8FAFC;
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
    font-size: 0.74rem;
}

/* Typing / loading indicator */
.stApp .stMain .chat-typing {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    min-height: 1.75rem;
}

.stApp .stMain .chat-typing-dots {
    display: inline-flex;
    gap: 0.25rem;
}

.stApp .stMain .chat-typing-dots span {
    width: 0.45rem;
    height: 0.45rem;
    border-radius: 999px;
    background-color: #6D28D9;
    animation: appTyping 1.2s infinite ease-in-out;
}

.stApp .stMain .chat-typing-dots span:nth-child(2) {
    animation-delay: 0.15s;
}

.stApp .stMain .chat-typing-dots span:nth-child(3) {
    animation-delay: 0.3s;
}

.stApp .stMain .chat-typing-label {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
    font-size: 0.92rem;
}

.stApp .stMain [data-testid="stChatMessage"] a,
.stApp .stMain a {
    color: #1D4ED8 !important;
    -webkit-text-fill-color: #1D4ED8 !important;
    text-decoration-color: currentColor;
}

/* Captions, muted text, status, loading, and informational content */
.stApp .stMain .stCaption,
.stApp .stMain [data-testid="stCaptionContainer"],
.stApp .stMain [data-testid="stCaptionContainer"] p,
.stApp .stMain [data-testid="stCaptionContainer"] span {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

.stApp .stMain [data-testid="stAlert"],
.stApp .stMain [data-testid="stAlert"] p,
.stApp .stMain [data-testid="stAlert"] span,
.stApp .stMain [data-testid="stAlert"] li,
.stApp .stMain [data-testid="stAlert"] [data-testid="stMarkdownContainer"],
.stApp .stMain [data-testid="stSpinner"],
.stApp .stMain [data-testid="stSpinner"] p,
.stApp .stMain [data-testid="stSpinner"] span,
.stApp .stMain [data-testid="stStatus"],
.stApp .stMain [data-testid="stStatus"] p,
.stApp .stMain [data-testid="stStatus"] span {
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
    opacity: 1 !important;
}

/* Light-theme alert surfaces and readable alert text */
.stApp .stMain [data-testid="stAlertContainer"] {
    background-color: transparent !important;
    border: 0 !important;
    padding: 0 !important;
    border-radius: 12px !important;
}

.stApp .stMain [data-testid="stAlertContentError"] {
    background-color: #FEF2F2 !important;
    border: 1px solid #FECACA !important;
    border-radius: 12px !important;
    padding: 0.65rem 0.8rem !important;
}

.stApp .stMain [data-testid="stAlertContentInfo"] {
    background-color: #EFF6FF !important;
    border: 1px solid #BFDBFE !important;
    border-radius: 12px !important;
    padding: 0.65rem 0.8rem !important;
}

.stApp .stMain [data-testid="stAlertContentWarning"] {
    background-color: #FFFBEB !important;
    border: 1px solid #FDE68A !important;
    border-radius: 12px !important;
    padding: 0.65rem 0.8rem !important;
}

.stApp .stMain [data-testid="stAlertContentSuccess"] {
    background-color: #F0FDF4 !important;
    border: 1px solid #BBF7D0 !important;
    border-radius: 12px !important;
    padding: 0.65rem 0.8rem !important;
}

.stApp .stMain [data-testid="stAlertContentError"] [data-testid="stMarkdownContainer"],
.stApp .stMain [data-testid="stAlertContentError"] [data-testid="stMarkdownContainer"] p,
.stApp .stMain [data-testid="stAlertContentError"] [data-testid="stMarkdownContainer"] span,
.stApp .stMain [data-testid="stAlertContentError"] p,
.stApp .stMain [data-testid="stAlertContentError"] span {
    color: #991B1B !important;
    -webkit-text-fill-color: #991B1B !important;
    opacity: 1 !important;
}

.stApp .stMain [data-testid="stAlertContentInfo"] [data-testid="stMarkdownContainer"],
.stApp .stMain [data-testid="stAlertContentInfo"] [data-testid="stMarkdownContainer"] p,
.stApp .stMain [data-testid="stAlertContentInfo"] [data-testid="stMarkdownContainer"] span,
.stApp .stMain [data-testid="stAlertContentInfo"] p,
.stApp .stMain [data-testid="stAlertContentInfo"] span {
    color: #1E3A8A !important;
    -webkit-text-fill-color: #1E3A8A !important;
    opacity: 1 !important;
}

.stApp .stMain [data-testid="stAlertContentWarning"] [data-testid="stMarkdownContainer"],
.stApp .stMain [data-testid="stAlertContentWarning"] [data-testid="stMarkdownContainer"] p,
.stApp .stMain [data-testid="stAlertContentWarning"] [data-testid="stMarkdownContainer"] span,
.stApp .stMain [data-testid="stAlertContentWarning"] p,
.stApp .stMain [data-testid="stAlertContentWarning"] span {
    color: #92400E !important;
    -webkit-text-fill-color: #92400E !important;
    opacity: 1 !important;
}

.stApp .stMain [data-testid="stAlertContentSuccess"] [data-testid="stMarkdownContainer"],
.stApp .stMain [data-testid="stAlertContentSuccess"] [data-testid="stMarkdownContainer"] p,
.stApp .stMain [data-testid="stAlertContentSuccess"] [data-testid="stMarkdownContainer"] span,
.stApp .stMain [data-testid="stAlertContentSuccess"] p,
.stApp .stMain [data-testid="stAlertContentSuccess"] span {
    color: #166534 !important;
    -webkit-text-fill-color: #166534 !important;
    opacity: 1 !important;
}

/* Separators */
.stApp .stMain hr,
.stApp .stMain .stDivider,
.stApp .stMain .stDivider hr,
.stApp .stMain [data-testid="stDivider"],
.stApp .stMain [data-testid="stDivider"] hr {
    border-color: #CBD5E1 !important;
    border-top-color: #CBD5E1 !important;
    border-bottom-color: #CBD5E1 !important;
    opacity: 1 !important;
}

.stApp .stMain hr {
    border: 0 !important;
    border-top: 1px solid #CBD5E1 !important;
    background: transparent !important;
    height: 1px !important;
}

@keyframes appFadeSlideIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes appSlideIn {
    from {
        opacity: 0;
        transform: translateX(-8px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes appTyping {
    0%,
    80%,
    100% {
        opacity: 0.25;
        transform: translateY(0);
    }
    40% {
        opacity: 1;
        transform: translateY(-3px);
    }
}

@media (max-width: 768px) {
    .block-container {
        padding-top: 1.6rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .stApp .stMain .st-key-chat_history {
        padding: 0.7rem 0.7rem 0.85rem !important;
    }

    .stApp .stMain [data-testid="stChatMessage"] {
        max-width: 94%;
        padding: 0.7rem 0.8rem;
    }

    .stApp .stMain .chat-empty-state {
        min-height: 300px;
        padding: 1.25rem 0.75rem;
    }

    .stApp .stMain .chat-empty-hints {
        flex-direction: column;
        align-items: center;
    }
}

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        scroll-behavior: auto !important;
        transition-duration: 0.01ms !important;
    }

    [data-testid="stChatMessage"]:hover,
    button:hover:not(:disabled) {
        transform: none !important;
    }
}
</style>
"""
