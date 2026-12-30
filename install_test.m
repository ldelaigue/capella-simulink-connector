assert(usejava('jvm'), 'MATLAB JVM is unavailable');
assert(exist('repro.Bonjour', 'class') == 0, 'Class unexpectedly available before installation');
info = matlab.addons.toolbox.installToolbox(fullfile(pwd, 'resultats', 'repro-r2021a.mltbx'));
disp(info);
assert(strcmp(char(javaMethod('message', 'repro.Bonjour')), 'Bonjour MATLAB'));
disp('Class loaded successfully after installation.');
