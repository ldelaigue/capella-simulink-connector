import hashlib
import pathlib
import xml.etree.ElementTree as ET
import zipfile

source = pathlib.Path('toolbox/java_lib/bonjour.jar').read_bytes()
with zipfile.ZipFile('resultats/repro-r2021a.mltbx') as archive:
    jars = [name for name in archive.namelist() if name.endswith('/java_lib/bonjour.jar')]
    assert len(jars) == 1, f'Expected one JAR in the package, found {jars}'
    packaged = archive.read(jars[0])
    assert source == packaged, 'Packaged JAR differs from the original'
    print('JAR SHA-256:', hashlib.sha256(packaged).hexdigest())
    config = ET.fromstring(archive.read('metadata/configuration.xml'))
    paths = [element.text for element in config.iter() if element.tag.endswith('javaClassPath')]
    print('Java class paths:', paths)
    assert any(path and path.replace('\\', '/').endswith('/java_lib/bonjour.jar') for path in paths), 'JAR missing from Java classpath configuration'
