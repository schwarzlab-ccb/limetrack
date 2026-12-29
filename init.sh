cp backend/gui/_models.py backend/gui/models.py
if [ -d "backend/gui/config" ]; then
    cp backend/gui/_config/* backend/gui/config/
else
    cp -r backend/gui/_config backend/gui/config
fi
cp dash_app/config/_config.toml dash_app/config/config.toml
cp backend/gui/utils/_validators.py backend/gui/utils/validators.py