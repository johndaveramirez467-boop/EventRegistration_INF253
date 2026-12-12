package ph.edu.nu.severino.eventregistration;

import android.content.Intent;
import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    public static final String EXTRA_NAME = "ph.edu.nu.severino.eventregistration.EXTRA_NAME";
    public static final String EXTRA_EMAIL = "ph.edu.nu.severino.eventregistration.EXTRA_EMAIL";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        EditText nameInput = findViewById(R.id.nameInput);
        EditText emailInput = findViewById(R.id.emailInput);
        Button registerButton = findViewById(R.id.registerButton);
        TextView statusText = findViewById(R.id.statusText);

        registerButton.setOnClickListener(v -> {
            String name = nameInput.getText().toString().trim();
            String email = emailInput.getText().toString().trim();

            if (name.isEmpty()) {
                statusText.setText("Enter your full name first.");
                return;
            }

            if (email.isEmpty()) {
                statusText.setText("Enter your student email first.");
                return;
            }

            Intent intent = new Intent(MainActivity.this, RegistrationDetailsActivity.class);
            intent.putExtra(EXTRA_NAME, name);
            intent.putExtra(EXTRA_EMAIL, email);
            startActivity(intent);
        });
    }
}