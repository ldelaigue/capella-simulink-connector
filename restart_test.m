assert(usejava('jvm'), 'MATLAB JVM is unavailable');
assert(strcmp(char(javaMethod('message', 'repro.Bonjour')), 'Bonjour MATLAB'));
disp('Class loaded successfully in a new MATLAB session.');
