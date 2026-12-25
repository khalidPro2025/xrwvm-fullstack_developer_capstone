#!/bin/bash

set -e

cd /home/project/xrwvm-fullstack_developer_capstone

echo "=================================="
echo " IBM FULL STACK CAPSTONE"
echo " GitHub Update"
echo "=================================="

echo "Verification des modifications..."
git status --short

echo "Ajout des fichiers..."
git add .

if git diff --cached --quiet; then
    echo "Aucune modification a enregistrer."
else
    echo "Fichiers prepares :"
    git diff --cached --name-only

    read -r -p "Confirmer le commit ? (o/N) : " confirmation

    if [ "$confirmation" != "o" ]; then
        echo "Commit annule."
        exit 0
    fi

    MESSAGE="${1:-Update IBM Full Stack Capstone}"

    git commit -m "$MESSAGE"
fi

echo "Envoi vers GitHub..."
git push origin main

echo "=================================="
echo " Mise a jour terminee !"
echo "=================================="
