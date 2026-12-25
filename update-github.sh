#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="/home/project/xrwvm-fullstack_developer_capstone"
REPO_SSH="git@github.com:khalidPro2025/xrwvm-fullstack_developer_capstone.git"

# Couleurs (désactivées si non-TTY)
if [ -t 1 ]; then
  GREEN='\033[0;32m'
  YELLOW='\033[1;33m'
  RED='\033[0;31m'
  BLUE='\033[0;34m'
  NC='\033[0m'
else
  GREEN='' YELLOW='' RED='' BLUE='' NC=''
fi

info() { echo -e "${BLUE}[INFO]${NC} $*"; }
ok()   { echo -e "${GREEN}[OK]${NC} $*"; }
warn() { echo -e "${YELLOW}[WARN]${NC} $*"; }
err()  { echo -e "${RED}[ERR]${NC} $*" >&2; }

cd "$REPO_DIR"

echo "=================================="
echo " IBM FULL STACK CAPSTONE"
echo " GitHub Update (SSH)"
echo "=================================="

git rev-parse --is-inside-work-tree >/dev/null 2>&1 || {
  err "Ce dossier n'est pas un dépôt Git."
  exit 1
}

# 1. Vérifier / basculer origin en SSH
CURRENT_URL="$(git remote get-url origin 2>/dev/null || true)"
if [ -z "$CURRENT_URL" ]; then
  info "Ajout de la remote origin en SSH..."
  git remote add origin "$REPO_SSH"
elif [[ "$CURRENT_URL" == https://* ]]; then
  warn "Remote actuelle en HTTPS ($CURRENT_URL)."
  if [ "${AUTO_SWITCH_SSH:-1}" = "1" ]; then
    info "Bascule automatique vers SSH : $REPO_SSH"
    git remote set-url origin "$REPO_SSH"
  else
    err "Passez origin en SSH : git remote set-url origin $REPO_SSH"
    exit 1
  fi
fi

# 2. Vérifier l'authentification SSH
if [ "${SKIP_SSH_CHECK:-0}" != "1" ]; then
  info "Vérification de la connexion SSH GitHub..."
  set +e
  SSH_OUT="$(ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new -T git@github.com 2>&1)"
  SSH_RC=$?
  set -e
  if [[ "$SSH_OUT" != *"successfully authenticated"* ]] && [ "$SSH_RC" -ne 1 ]; then
    err "Authentification SSH échouée."
    echo "$SSH_OUT" >&2
    exit 1
  fi
  ok "Clé SSH validée par GitHub."
fi

# 3. Branche et récupération distante
BRANCH="$(git rev-parse --abbrev-ref HEAD)"
info "Branche courante : $BRANCH"
git fetch origin "$BRANCH" --quiet 2>/dev/null || warn "Impossible de faire git fetch (réseau ou première branche)."

# 4. État court + staging + confirmation
info "Vérification des modifications..."
git status --short

info "Ajout des fichiers..."
git add .

if git diff --cached --quiet; then
  warn "Aucune modification a enregistrer."
else
  echo "Fichiers prepares :"
  git diff --cached --name-only

  if [ "${AUTO_COMMIT:-0}" != "1" ] && [ -t 0 ]; then
    read -r -p "Confirmer le commit ? (o/N) : " confirmation
    case "${confirmation:-}" in
      o|O) ;;
      *)
        warn "Commit annule."
        exit 0
        ;;
    esac
  fi

  MESSAGE="${1:-Update IBM Full Stack Capstone}"
  git commit -m "$MESSAGE"
  ok "Commit créé : $MESSAGE"
fi

# 5. Rebase prudent si la branche distante est en avance
if git rev-parse --verify "origin/$BRANCH" >/dev/null 2>&1; then
  BEHIND="$(git rev-list --count "HEAD..origin/$BRANCH" 2>/dev/null || echo 0)"
  if [ "$BEHIND" -gt 0 ]; then
    warn "La branche distante a $BEHIND commit(s) d'avance. Rebase en cours..."
    git pull --rebase --autostash origin "$BRANCH"
  fi
fi

# 6. Envoi vers GitHub
info "Envoi vers GitHub..."
git push -u origin "$BRANCH"

echo "=================================="
echo " Mise a jour terminee !"
echo "=================================="
