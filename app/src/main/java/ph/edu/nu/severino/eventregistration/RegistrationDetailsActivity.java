package ph.edu.nu.severino.eventregistration;

import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.os.Bundle;
import android.widget.Button;
import android.widget.TextView;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

public class RegistrationDetailsActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_registration_details);

        TextView detailsNameText = findViewById(R.id.detailsNameText);
        TextView detailsEmailText = findViewById(R.id.detailsEmailText);
        Button shareButton = findViewById(R.id.shareButton);

        String name = getIntent().getStringExtra(MainActivity.EXTRA_NAME);
        String email = getIntent().getStringExtra(MainActivity.EXTRA_EMAIL);

        if (name == null) {
            name = "Name not provided";
        }
        if (email == null) {
            email = "Email not provided";
        }

        detailsNameText.setText("Registered: " + name);
        detailsEmailText.setText(email);

        shareButton.setOnClickListener(v -> {
            String currentName = getIntent().getStringExtra(MainActivity.EXTRA_NAME);
            if (currentName == null) {
                currentName = "Name not provided";
            }
            Intent shareIntent = new Intent(Intent.ACTION_SEND);
            shareIntent.setType("text/plain");
            shareIntent.putExtra(Intent.EXTRA_TEXT, "Registered: " + currentName);
            try {
                startActivity(Intent.createChooser(shareIntent, "Share registration"));
            } catch (ActivityNotFoundException e) {
                Toast.makeText(this, "No app available to share.", Toast.LENGTH_SHORT).show();
            }
        });
    }
}
